"""Tests for telugu_code_lab.grader."""

from pathlib import Path

from telugu_code_lab.grader import compare_sql_results, grade_exercise, grade_python
from telugu_code_lab.registry import get_exercise


def test_all_reference_solutions_pass():
    for slug in (
        "kirana-shop-bill",
        "hostel-mess-split",
        "cricket-scorecard",
        "canteen-orders",
        "bus-pass-renewals",
    ):
        ex = get_exercise(slug)
        assert ex is not None
        result = grade_exercise(ex, ex.solution_path)
        assert result.passed, f"{slug} failed: {result.summary} {result.details}"


def test_python_wrong_solution_reports_helpful_failure(tmp_path: Path):
    ex = get_exercise("kirana-shop-bill")
    assert ex is not None
    bad_file = tmp_path / "bad_bill.py"
    bad_file.write_text("def calculate_bill(items):\n    return 0.0\n", encoding="utf-8")

    result = grade_python(ex, bad_file)
    assert not result.passed
    assert "failed" in result.summary.lower()
    assert len(result.details) >= 1


def test_python_timeout_is_caught(tmp_path: Path):
    ex = get_exercise("kirana-shop-bill")
    assert ex is not None
    slow_file = tmp_path / "slow.py"
    slow_file.write_text(
        "import time\ndef calculate_bill(items):\n    time.sleep(5)\n    return 0.0\n",
        encoding="utf-8",
    )

    result = grade_python(ex, slow_file, timeout=1)
    assert not result.passed
    assert result.timed_out


def test_sql_compare_order_ignored_vs_required():
    cols = ["name", "score"]
    exp = [["A", 10], ["B", 20]]
    act = [["B", 20], ["A", 10]]

    unordered = compare_sql_results(cols, exp, cols, act, order_matters=False)
    assert unordered.passed

    ordered = compare_sql_results(cols, exp, cols, act, order_matters=True)
    assert not ordered.passed
    assert any("order" in line.lower() for line in ordered.details)


def test_sql_starter_fails_gracefully():
    ex = get_exercise("canteen-orders")
    assert ex is not None
    result = grade_exercise(ex, ex.starter_path)
    assert not result.passed
    assert len(result.details) >= 1
