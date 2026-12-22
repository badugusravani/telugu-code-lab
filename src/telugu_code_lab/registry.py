"""Discover exercises from metadata.json files and track learner progress."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

VALID_TRACKS = ("python", "sql")
VALID_DIFFICULTIES = ("easy", "medium", "hard")
DIFFICULTY_ORDER = {"easy": 0, "medium": 1, "hard": 2}
DEFAULT_PROGRESS_FILE = Path(".telugu_code_lab_progress.json")


@dataclass(frozen=True)
class Exercise:
    """Represents a single Telugu Code Lab exercise loaded from disk."""

    slug: str
    title_en: str
    title_te: str
    track: str
    difficulty: str
    concepts: list[str]
    author_github: str
    hints_en: list[str]
    hints_te: list[str]
    common_mistake_en: str
    common_mistake_te: str
    path: Path
    order_matters: bool = False
    expected_result: dict[str, Any] | None = None
    raw_metadata: dict[str, Any] = field(default_factory=dict, repr=False)

    @property
    def problem_en_path(self) -> Path:
        return self.path / "problem.en.md"

    @property
    def problem_te_path(self) -> Path:
        return self.path / "problem.te.md"

    @property
    def starter_path(self) -> Path:
        return self.path / ("starter.py" if self.track == "python" else "starter.sql")

    @property
    def solution_path(self) -> Path:
        return self.path / ("solution.py" if self.track == "python" else "solution.sql")

    @property
    def test_path(self) -> Path:
        return self.path / "test_solution.py"

    @property
    def schema_path(self) -> Path:
        return self.path / "schema.sql"


def find_repo_root(start: Path | None = None) -> Path:
    """Find the repository root containing the ``exercises/`` directory."""
    candidate = (start or Path.cwd()).resolve()
    for path in (candidate, *candidate.parents):
        if (path / "exercises").is_dir():
            return path
    package_root = Path(__file__).resolve().parents[2]
    if (package_root / "exercises").is_dir():
        return package_root
    return candidate


def load_exercise(exercise_dir: Path) -> Exercise:
    """Load an Exercise from a directory containing metadata.json."""
    meta_path = exercise_dir / "metadata.json"
    if not meta_path.is_file():
        raise FileNotFoundError(f"Missing metadata.json in {exercise_dir}")

    data = json.loads(meta_path.read_text(encoding="utf-8"))
    return Exercise(
        slug=data["slug"],
        title_en=data["title_en"],
        title_te=data["title_te"],
        track=data["track"],
        difficulty=data["difficulty"],
        concepts=list(data.get("concepts", [])),
        author_github=data["author_github"],
        hints_en=list(data.get("hints_en", [])),
        hints_te=list(data.get("hints_te", [])),
        common_mistake_en=data["common_mistake_en"],
        common_mistake_te=data["common_mistake_te"],
        path=exercise_dir.resolve(),
        order_matters=bool(data.get("order_matters", False)),
        expected_result=data.get("expected_result"),
        raw_metadata=data,
    )


def discover_exercises(
    exercises_dir: Path | None = None,
    track: str | None = None,
    difficulty: str | None = None,
) -> list[Exercise]:
    """Discover all exercises under ``exercises/<track>/<slug>/``."""
    base = exercises_dir or (find_repo_root() / "exercises")
    if not base.is_dir():
        return []

    found: list[Exercise] = []
    for meta_path in sorted(base.rglob("metadata.json")):
        exercise = load_exercise(meta_path.parent)
        if track and exercise.track != track:
            continue
        if difficulty and exercise.difficulty != difficulty:
            continue
        found.append(exercise)

    found.sort(
        key=lambda ex: (
            VALID_TRACKS.index(ex.track) if ex.track in VALID_TRACKS else 99,
            DIFFICULTY_ORDER.get(ex.difficulty, 99),
            ex.slug,
        )
    )
    return found


def get_exercise(slug: str, exercises_dir: Path | None = None) -> Exercise | None:
    """Return the exercise matching ``slug``, or ``None`` if not found."""
    for ex in discover_exercises(exercises_dir=exercises_dir):
        if ex.slug == slug:
            return ex
    return None


def load_progress(progress_path: Path | None = None) -> dict[str, Any]:
    """Load local learner progress (completed slugs and revealed hint counts)."""
    path = progress_path or (find_repo_root() / DEFAULT_PROGRESS_FILE)
    if not path.is_file():
        return {"completed": [], "hints_shown": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return {"completed": [], "hints_shown": {}}
        return {
            "completed": list(data.get("completed", [])),
            "hints_shown": dict(data.get("hints_shown", {})),
        }
    except (json.JSONDecodeError, OSError):
        return {"completed": [], "hints_shown": {}}


def save_progress(progress: dict[str, Any], progress_path: Path | None = None) -> None:
    """Persist local learner progress as JSON."""
    path = progress_path or (find_repo_root() / DEFAULT_PROGRESS_FILE)
    path.write_text(json.dumps(progress, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def mark_completed(slug: str, progress_path: Path | None = None) -> None:
    """Record an exercise slug as completed."""
    progress = load_progress(progress_path)
    if slug not in progress["completed"]:
        progress["completed"].append(slug)
        progress["completed"].sort()
    save_progress(progress, progress_path)


def next_hint_index(slug: str, total_hints: int, progress_path: Path | None = None) -> int:
    """Return the 0-based index of the next hint to show and advance the counter."""
    progress = load_progress(progress_path)
    shown = int(progress["hints_shown"].get(slug, 0))
    index = min(shown, max(total_hints - 1, 0))
    if shown < total_hints:
        progress["hints_shown"][slug] = shown + 1
        save_progress(progress, progress_path)
    return index


def reset_hints(slug: str, progress_path: Path | None = None) -> None:
    """Reset the revealed hint counter for an exercise slug."""
    progress = load_progress(progress_path)
    progress["hints_shown"].pop(slug, None)
    save_progress(progress, progress_path)
