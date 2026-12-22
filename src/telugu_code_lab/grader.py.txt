"""Grade Python submissions in a subprocess and SQL submissions in memory."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import textwrap
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from telugu_code_lab.registry import Exercise

DEFAULT_TIMEOUT_SECONDS = 5

_PYTHON_RUNNER = textwrap.dedent(
    """
    import importlib.util
    import inspect
    import json
    import sys
    import traceback

    submission_path = sys.argv[1]
    test_path = sys.argv[2]

    def load_module(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            raise ImportError(f"Cannot load module {name} from {path}")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
        return mod

    result = {"passed": 0, "failed": 0, "failures": []}
    try:
        sub_mod = load_module("solution", submission_path)
        sys.modules["solution"] = sub_mod
        test_mod = load_module("exercise_tests", test_path)
    except Exception as exc:
        result["failed"] = 1
        result["failures"].append({
            "test": "module_load",
            "message": f"{type(exc).__name__}: {exc}",
            "traceback": traceback.format_exc(limit=4),
        })
        print(json.dumps(result))
        sys.exit(0)

    test_funcs = [
        (name, obj)
        for name, obj in inspect.getmembers(test_mod, inspect.isfunction)
        if name.startswith("test_")
    ]

    if not test_funcs:
        result["failed"] = 1
        result["failures"].append({
            "test": "discovery",
            "message": "No test_* functions found in test_solution.py",
            "traceback": "",
        })
    else:
        for name, func in test_funcs:
            try:
                func()
                result["passed"] += 1
            except AssertionError as exc:
                result["failed"] += 1
                result["failures"].append({
                    "test": name,
                    "message": str(exc) or "Assertion failed",
                    "traceback": traceback.format_exc(limit=4),
                })
            except Exception as exc:
                result["failed"] = result["failed"] + 1
                result["failures"].append({
                    "test": name,
                    "message": f"{type(exc).__name__}: {exc}",
                    "traceback": traceback.format_exc(limit=4),
                })

    print(json.dumps(result))
    """
)


@dataclass(frozen=True)
class GradeResult:
    """Structured result returned by Python and SQL graders."""

    passed: bool
    summary: str
    details: list[str]
    timed_out: bool = False


def normalize_cell(value: Any) -> Any:
    """Normalize SQLite values so JSON-loaded expected results compare cleanly."""
    if isinstance(value, float):
        return round(value, 6)
    return value


def run_sql_query(schema_sql: str, query_sql: str) -> tuple[list[str], list[list[Any]]]:
    """Execute ``schema_sql`` and ``query_sql`` on a throwaway in-memory SQLite DB."""
    cleaned = query_sql.strip()
    if not cleaned:
        raise ValueError("SQL file is empty. Write your SELECT query before checking.")

    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript(schema_sql)
        cursor = conn.execute(cleaned)
        if cursor.description is None:
            raise ValueError("Query did not return any result rows. Use a SELECT statement.")
        columns = [col[0] for col in cursor.description]
        rows = [[normalize_cell(cell) for cell in row] for row in cursor.fetchall()]
        return columns, rows
    finally:
        conn.close()


def _row_key(row: list[Any]) -> tuple[str, ...]:
    """Create a hashable key for row multiset comparison."""
    return tuple(json.dumps(cell, sort_keys=True, ensure_ascii=False) for cell in row)


def compare_sql_results(
    expected_cols: list[str],
    expected_rows: list[list[Any]],
    actual_cols: list[str],
    actual_rows: list[list[Any]],
    order_matters: bool = False,
) -> GradeResult:
    """Compare SQL columns and rows and return a helpful diff on mismatch."""
    exp_cols_norm = [c.lower() for c in expected_cols]
    act_cols_norm = [c.lower() for c in actual_cols]

    norm_exp_rows = [[normalize_cell(c) for c in row] for row in expected_rows]
    norm_act_rows = [[normalize_cell(c) for c in row] for row in actual_rows]

    details: list[str] = []
    if exp_cols_norm != act_cols_norm:
        details.append(f"Column mismatch: expected {expected_cols}, got {actual_cols}.")
        return GradeResult(
            passed=False,
            summary="FAIL — column names or count do not match expected output.",
            details=details,
        )

    if order_matters:
        if norm_exp_rows == norm_act_rows:
            return GradeResult(
                passed=True,
                summary=f"PASS — matched {len(norm_act_rows)} rows in the required order.",
                details=[],
            )
        details.append(f"Expected {len(norm_exp_rows)} row(s), got {len(norm_act_rows)} row(s).")
        if Counter(map(_row_key, norm_exp_rows)) == Counter(map(_row_key, norm_act_rows)):
            details.append("All rows are present, but row order does not match ORDER BY.")
        pairs = zip(norm_exp_rows, norm_act_rows, strict=False)
        for idx, (exp_row, act_row) in enumerate(pairs, start=1):
            if exp_row != act_row:
                details.append(f"First mismatch at row {idx}: expected {exp_row}, got {act_row}.")
                break
        else:
            if len(norm_act_rows) > len(norm_exp_rows):
                details.append(f"Extra row(s), starting with: {norm_act_rows[len(norm_exp_rows)]}")
            elif len(norm_exp_rows) > len(norm_act_rows):
                details.append(
                    f"Missing row(s), starting with: {norm_exp_rows[len(norm_act_rows)]}"
                )
        return GradeResult(
            passed=False,
            summary="FAIL — query output does not match expected rows/order.",
            details=details,
        )

    exp_counter = Counter(map(_row_key, norm_exp_rows))
    act_counter = Counter(map(_row_key, norm_act_rows))
    if exp_counter == act_counter:
        return GradeResult(
            passed=True,
            summary=f"PASS — matched {len(norm_act_rows)} row(s).",
            details=[],
        )

    missing_keys = list((exp_counter - act_counter).elements())
    extra_keys = list((act_counter - exp_counter).elements())
    details.append(f"Expected {len(norm_exp_rows)} row(s), got {len(norm_act_rows)} row(s).")
    if missing_keys:
        sample = [[json.loads(c) for c in item] for item in missing_keys[:3]]
        details.append(f"Missing row(s) (showing up to 3): {sample}")
    if extra_keys:
        sample = [[json.loads(c) for c in item] for item in extra_keys[:3]]
        details.append(f"Unexpected extra row(s) (showing up to 3): {sample}")

    return GradeResult(
        passed=False,
        summary="FAIL — query rows do not match expected result set.",
        details=details,
    )


def grade_python(
    exercise: Exercise,
    submission_path: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> GradeResult:
    """Run a learner's Python submission against ``test_solution.py`` in a subprocess."""
    if not submission_path.is_file():
        return GradeResult(
            passed=False,
            summary=f"FAIL — submission file not found: {submission_path}",
            details=[],
        )

    try:
        proc = subprocess.run(
            [
                sys.executable,
                "-c",
                _PYTHON_RUNNER,
                str(submission_path.resolve()),
                str(exercise.test_path.resolve()),
            ],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(exercise.path),
        )
    except subprocess.TimeoutExpired:
        return GradeResult(
            passed=False,
            summary=f"FAIL — timed out after {timeout} second(s).",
            details=["Check for infinite loops or very slow code."],
            timed_out=True,
        )

    stdout = proc.stdout.strip().splitlines()
    if not stdout:
        err = proc.stderr.strip() or "No output from test runner."
        return GradeResult(
            passed=False,
            summary="FAIL — could not run tests on your submission.",
            details=[err],
        )

    try:
        payload = json.loads(stdout[-1])
    except json.JSONDecodeError:
        details = [proc.stdout.strip()]
        if proc.stderr.strip():
            details.append(proc.stderr.strip())
        return GradeResult(
            passed=False,
            summary="FAIL — unexpected runner output (avoid print statements on import).",
            details=details,
        )

    passed = int(payload.get("passed", 0))
    failed = int(payload.get("failed", 0))
    failures = payload.get("failures", [])

    if failed == 0 and passed > 0:
        return GradeResult(
            passed=True,
            summary=f"PASS — {passed}/{passed} tests passed.",
            details=[],
        )

    details = []
    for item in failures:
        details.append(f"[{item['test']}] {item['message']}")
    return GradeResult(
        passed=False,
        summary=f"FAIL — {passed} passed, {failed} failed.",
        details=details,
    )


def grade_sql(exercise: Exercise, submission_path: Path) -> GradeResult:
    """Run a learner's SQL file against ``schema.sql`` and compare against expected output."""
    if not submission_path.is_file():
        return GradeResult(
            passed=False,
            summary=f"FAIL — submission file not found: {submission_path}",
            details=[],
        )

    schema_sql = exercise.schema_path.read_text(encoding="utf-8")
    query_sql = submission_path.read_text(encoding="utf-8")

    try:
        actual_cols, actual_rows = run_sql_query(schema_sql, query_sql)
    except (sqlite3.Error, ValueError) as exc:
        return GradeResult(
            passed=False,
            summary="FAIL — SQL error while running your query.",
            details=[str(exc)],
        )

    if exercise.expected_result and "columns" in exercise.expected_result:
        expected_cols = list(exercise.expected_result["columns"])
        expected_rows = list(exercise.expected_result["rows"])
    else:
        solution_sql = exercise.solution_path.read_text(encoding="utf-8")
        expected_cols, expected_rows = run_sql_query(schema_sql, solution_sql)

    return compare_sql_results(
        expected_cols=expected_cols,
        expected_rows=expected_rows,
        actual_cols=actual_cols,
        actual_rows=actual_rows,
        order_matters=exercise.order_matters,
    )


def grade_exercise(
    exercise: Exercise,
    submission_path: Path,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> GradeResult:
    """Dispatch grading based on the exercise track."""
    if exercise.track == "python":
        return grade_python(exercise, submission_path, timeout=timeout)
    if exercise.track == "sql":
        return grade_sql(exercise, submission_path)
    return GradeResult(
        passed=False,
        summary=f"FAIL — unsupported track: {exercise.track}",
        details=[],
    )
