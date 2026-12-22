"""Tests for telugu_code_lab.registry."""

from pathlib import Path

from telugu_code_lab.registry import (
    discover_exercises,
    get_exercise,
    load_progress,
    mark_completed,
    next_hint_index,
    reset_hints,
)


def test_discover_all_seed_exercises():
    exercises = discover_exercises()
    assert len(exercises) == 5
    slugs = {ex.slug for ex in exercises}
    assert slugs == {
        "kirana-shop-bill",
        "hostel-mess-split",
        "cricket-scorecard",
        "canteen-orders",
        "bus-pass-renewals",
    }


def test_filter_by_track_and_difficulty():
    py_easy = discover_exercises(track="python", difficulty="easy")
    assert {ex.slug for ex in py_easy} == {"kirana-shop-bill", "hostel-mess-split"}

    sql_med = discover_exercises(track="sql", difficulty="medium")
    assert [ex.slug for ex in sql_med] == ["bus-pass-renewals"]


def test_get_exercise_found_and_missing():
    ex = get_exercise("kirana-shop-bill")
    assert ex is not None
    assert ex.track == "python"
    assert get_exercise("does-not-exist") is None


def test_progress_and_hints_persistence(tmp_path: Path):
    progress_file = tmp_path / "progress.json"
    mark_completed("kirana-shop-bill", progress_file)
    assert load_progress(progress_file)["completed"] == ["kirana-shop-bill"]

    assert next_hint_index("kirana-shop-bill", 3, progress_file) == 0
    assert next_hint_index("kirana-shop-bill", 3, progress_file) == 1
    assert next_hint_index("kirana-shop-bill", 3, progress_file) == 2
    assert next_hint_index("kirana-shop-bill", 3, progress_file) == 2

    reset_hints("kirana-shop-bill", progress_file)
    assert next_hint_index("kirana-shop-bill", 3, progress_file) == 0
