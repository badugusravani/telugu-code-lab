#!/usr/bin/env python3
"""Generate the exercise index table inside README.md from metadata.json files."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from telugu_code_lab.registry import discover_exercises  # noqa: E402

START_MARKER = "<!-- EXERCISE_INDEX_START -->"
END_MARKER = "<!-- EXERCISE_INDEX_END -->"


def render_table() -> str:
    exercises = discover_exercises(REPO_ROOT / "exercises")
    lines = [
        "| Track | Level | Slug | Title (English / తెలుగు) | Concepts | Author |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for ex in exercises:
        concepts = ", ".join(ex.concepts)
        author = f"@{ex.author_github}"
        lines.append(
            f"| `{ex.track}` | `{ex.difficulty}` | `{ex.slug}` | "
            f"{ex.title_en} / {ex.title_te} | {concepts} | {author} |"
        )
    lines.append("")
    lines.append(f"*Total exercises: {len(exercises)}*")
    return "\n".join(lines)


def update_readme() -> None:
    readme_path = REPO_ROOT / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        raise RuntimeError(f"Markers {START_MARKER} / {END_MARKER} not found in README.md")

    before, rest = content.split(START_MARKER, 1)
    _, after = rest.split(END_MARKER, 1)
    new_content = f"{before}{START_MARKER}\n{render_table()}\n{END_MARKER}{after}"
    readme_path.write_text(new_content, encoding="utf-8")


if __name__ == "__main__":
    update_readme()
    print("Updated README.md exercise index.")
