"""Tests for tools/validate_exercises.py."""

import json
from pathlib import Path

from tools.validate_exercises import validate_all


def test_repo_exercises_pass_validation():
    count, errors = validate_all()
    assert count >= 5
    assert errors == []


def test_validator_catches_bad_sql_and_placeholder(tmp_path: Path):
    ex_dir = tmp_path / "sql" / "bad-sql"
    ex_dir.mkdir(parents=True)
    meta = {
        "slug": "bad-sql",
        "title_en": "Bad SQL",
        "title_te": "చెడు SQL",
        "track": "sql",
        "difficulty": "easy",
        "concepts": ["SELECT"],
        "author_github": "tester",
        "hints_en": ["Hint 1", "Hint 2"],
        "hints_te": ["సూచన 1", "సూచన 2"],
        "common_mistake_en": "Mistake",
        "common_mistake_te": "తప్పు",
        "order_matters": False,
        "expected_result": {"columns": ["id"], "rows": [[999]]},
    }
    (ex_dir / "metadata.json").write_text(json.dumps(meta), encoding="utf-8")
    (ex_dir / "problem.en.md").write_text("TODO_REPLACE short placeholder", encoding="utf-8")
    (ex_dir / "problem.te.md").write_text("ఇది ఒక సరైన తెలుగు వివరణ వాక్యం.", encoding="utf-8")
    (ex_dir / "schema.sql").write_text(
        "CREATE TABLE t (id INTEGER); INSERT INTO t VALUES (1);", encoding="utf-8"
    )
    (ex_dir / "starter.sql").write_text("SELECT id FROM t;", encoding="utf-8")
    (ex_dir / "solution.sql").write_text("SELECT id FROM t;", encoding="utf-8")

    count, errors = validate_all(tmp_path)
    assert count == 1
    assert any("placeholder" in e.lower() for e in errors)
    assert any("expected_result" in e for e in errors)


def test_validator_catches_missing_hints_and_bad_metadata(tmp_path: Path):
    ex_dir = tmp_path / "python" / "bad-meta"
    ex_dir.mkdir(parents=True)
    meta = {
        "slug": "wrong-slug",
        "title_en": "Bad Meta",
        "title_te": "తప్పు",
        "track": "python",
        "difficulty": "impossible",
        "concepts": [],
        "author_github": "",
        "hints_en": ["Only one hint"],
        "hints_te": ["ఒకే సూచన"],
        "common_mistake_en": "Mistake",
        "common_mistake_te": "తప్పు",
    }
    (ex_dir / "metadata.json").write_text(json.dumps(meta), encoding="utf-8")

    count, errors = validate_all(tmp_path)
    assert count == 1
    joined = " | ".join(errors)
    assert "difficulty" in joined
    assert "does not match directory name" in joined
    assert "at least 2 hints" in joined
