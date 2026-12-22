#!/usr/bin/env python3
"""Validate all exercises under exercises/ for structure, metadata, and correctness."""

from __future__ import annotations

import json
import re
import sqlite3
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from telugu_code_lab.grader import compare_sql_results, grade_python, run_sql_query  # noqa: E402
from telugu_code_lab.registry import VALID_DIFFICULTIES, VALID_TRACKS, load_exercise  # noqa: E402

REQUIRED_META_FIELDS = (
    "slug",
    "title_en",
    "title_te",
    "track",
    "difficulty",
    "concepts",
    "author_github",
    "hints_en",
    "hints_te",
    "common_mistake_en",
    "common_mistake_te",
)

PYTHON_REQUIRED_FILES = (
    "metadata.json",
    "problem.en.md",
    "problem.te.md",
    "starter.py",
    "solution.py",
    "test_solution.py",
)

SQL_REQUIRED_FILES = (
    "metadata.json",
    "problem.en.md",
    "problem.te.md",
    "schema.sql",
    "starter.sql",
    "solution.sql",
)

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLACEHOLDER_MARKERS = ("todo_replace", "<replace", "lorem ipsum", "[insert ", "placeholder text")


def _is_placeholder(text: str) -> bool:
    stripped = text.strip()
    if len(stripped) < 20:
        return True
    lower = stripped.lower()
    return any(marker in lower for marker in PLACEHOLDER_MARKERS)


def validate_exercise_dir(ex_dir: Path) -> list[str]:
    """Validate a single exercise directory and return a list of error strings."""
    errors: list[str] = []
    meta_path = ex_dir / "metadata.json"
    prefix = f"[{ex_dir.name}]"

    if not meta_path.is_file():
        return [f"{prefix} Missing metadata.json"]

    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{prefix} Invalid JSON in metadata.json: {exc}"]

    if not isinstance(meta, dict):
        return [f"{prefix} metadata.json must contain a JSON object"]

    for field in REQUIRED_META_FIELDS:
        if field not in meta:
            errors.append(f"{prefix} Missing required metadata field: {field}")

    track = meta.get("track")
    if track not in VALID_TRACKS:
        errors.append(f"{prefix} Invalid track '{track}' (expected one of {VALID_TRACKS})")
        return errors

    difficulty = meta.get("difficulty")
    if difficulty not in VALID_DIFFICULTIES:
        errors.append(
            f"{prefix} Invalid difficulty '{difficulty}' (expected one of {VALID_DIFFICULTIES})"
        )

    slug = meta.get("slug", "")
    if not isinstance(slug, str) or not SLUG_RE.match(slug):
        errors.append(f"{prefix} Invalid slug '{slug}' (use lowercase letters, digits, hyphens)")
    elif slug != ex_dir.name:
        errors.append(f"{prefix} Slug '{slug}' does not match directory name '{ex_dir.name}'")

    if ex_dir.parent.name != track:
        errors.append(
            f"{prefix} Directory track '{ex_dir.parent.name}' does not match metadata '{track}'"
        )

    str_fields = ("title_en", "title_te", "author_github", "common_mistake_en", "common_mistake_te")
    for str_field in str_fields:
        val = meta.get(str_field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{prefix} Field '{str_field}' must be a non-empty string")

    concepts = meta.get("concepts")
    if (
        not isinstance(concepts, list)
        or not concepts
        or not all(isinstance(c, str) and c.strip() for c in concepts)
    ):
        errors.append(f"{prefix} Field 'concepts' must be a non-empty list of strings")

    for hints_field in ("hints_en", "hints_te"):
        hints = meta.get(hints_field)
        if not isinstance(hints, list) or len(hints) < 2:
            errors.append(f"{prefix} Field '{hints_field}' must have at least 2 hints")
        elif not all(isinstance(h, str) and h.strip() for h in hints):
            errors.append(f"{prefix} Field '{hints_field}' contains an empty hint")

    required_files = PYTHON_REQUIRED_FILES if track == "python" else SQL_REQUIRED_FILES
    for filename in required_files:
        fpath = ex_dir / filename
        if not fpath.is_file():
            errors.append(f"{prefix} Missing required file: {filename}")

    if errors:
        return errors

    for md_file in ("problem.en.md", "problem.te.md"):
        content = (ex_dir / md_file).read_text(encoding="utf-8")
        if _is_placeholder(content):
            errors.append(f"{prefix} {md_file} is empty or contains placeholder text")

    exercise = load_exercise(ex_dir)

    if track == "python":
        starter_text = exercise.starter_path.read_text(encoding="utf-8")
        if not starter_text.strip():
            errors.append(f"{prefix} starter.py is empty")
        result = grade_python(exercise, exercise.solution_path)
        if not result.passed:
            errors.append(f"{prefix} solution.py failed tests: {result.summary} {result.details}")
    else:
        starter_text = exercise.starter_path.read_text(encoding="utf-8")
        if not starter_text.strip():
            errors.append(f"{prefix} starter.sql is empty")
        schema_sql = exercise.schema_path.read_text(encoding="utf-8")
        solution_sql = exercise.solution_path.read_text(encoding="utf-8")

        expected = meta.get("expected_result")
        if not isinstance(expected, dict) or "columns" not in expected or "rows" not in expected:
            errors.append(
                f"{prefix} SQL metadata.json must include expected_result with 'columns' and 'rows'"
            )
            return errors

        try:
            actual_cols, actual_rows = run_sql_query(schema_sql, solution_sql)
        except (sqlite3.Error, ValueError) as exc:
            errors.append(f"{prefix} solution.sql failed to run against schema.sql: {exc}")
            return errors

        cmp_result = compare_sql_results(
            expected_cols=list(expected["columns"]),
            expected_rows=list(expected["rows"]),
            actual_cols=actual_cols,
            actual_rows=actual_rows,
            order_matters=bool(meta.get("order_matters", False)),
        )
        if not cmp_result.passed:
            errors.append(
                f"{prefix} solution.sql does not match expected_result: "
                f"{cmp_result.summary} {cmp_result.details}"
            )

    return errors


def validate_all(exercises_dir: Path | None = None) -> tuple[int, list[str]]:
    """Validate every exercise directory and check for duplicate slugs."""
    base = exercises_dir or (REPO_ROOT / "exercises")
    if not base.is_dir():
        return 0, [f"Exercises directory not found: {base}"]

    all_errors: list[str] = []
    seen_slugs: dict[str, Path] = {}
    count = 0

    for track in VALID_TRACKS:
        track_dir = base / track
        if not track_dir.is_dir():
            continue
        for ex_dir in sorted(p for p in track_dir.iterdir() if p.is_dir()):
            count += 1
            errs = validate_exercise_dir(ex_dir)
            all_errors.extend(errs)
            meta_path = ex_dir / "metadata.json"
            if meta_path.is_file():
                try:
                    slug = json.loads(meta_path.read_text(encoding="utf-8")).get("slug")
                    if isinstance(slug, str) and slug:
                        if slug in seen_slugs:
                            all_errors.append(
                                f"Duplicate slug '{slug}' in {seen_slugs[slug]} and {ex_dir}"
                            )
                        else:
                            seen_slugs[slug] = ex_dir
                except json.JSONDecodeError:
                    pass

    return count, all_errors


def main() -> int:
    count, errors = validate_all()
    if errors:
        print(f"Validation FAILED ({len(errors)} error(s) across {count} exercise(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation PASSED: {count} exercise(s) checked, 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
