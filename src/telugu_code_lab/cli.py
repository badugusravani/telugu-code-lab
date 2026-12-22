"""Command-line interface for Telugu Code Lab."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from telugu_code_lab.grader import DEFAULT_TIMEOUT_SECONDS, grade_exercise
from telugu_code_lab.registry import (
    VALID_DIFFICULTIES,
    VALID_TRACKS,
    discover_exercises,
    get_exercise,
    load_progress,
    mark_completed,
    next_hint_index,
    reset_hints,
)


def cmd_list(args: argparse.Namespace) -> int:
    exercises = discover_exercises(track=args.track, difficulty=args.difficulty)
    if not exercises:
        print("No exercises found matching your filters.")
        return 0

    completed = set(load_progress()["completed"])
    print(f"{'Done':<6} {'Track':<8} {'Level':<8} {'Slug':<22} Title")
    print("-" * 74)
    for ex in exercises:
        mark = "[x]" if ex.slug in completed else "[ ]"
        title = ex.title_te if args.te else ex.title_en
        print(f"{mark:<6} {ex.track:<8} {ex.difficulty:<8} {ex.slug:<22} {title}")

    done_count = sum(1 for ex in exercises if ex.slug in completed)
    print(f"\nCompleted: {done_count}/{len(exercises)}")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    ex = get_exercise(args.slug)
    if ex is None:
        print(f"Exercise not found: {args.slug}", file=sys.stderr)
        return 1

    problem_file = ex.problem_te_path if args.te else ex.problem_en_path
    title = ex.title_te if args.te else ex.title_en

    print(f"# {title} ({ex.track} · {ex.difficulty})")
    print(f"Slug: {ex.slug}")
    print(f"Concepts: {', '.join(ex.concepts)}")
    print(f"Starter file: {ex.starter_path.name}")
    print()
    print(problem_file.read_text(encoding="utf-8").strip())
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    ex = get_exercise(args.slug)
    if ex is None:
        print(f"Exercise not found: {args.slug}", file=sys.stderr)
        return 1

    submission = Path(args.file)
    result = grade_exercise(ex, submission, timeout=args.timeout)
    print(f"[{ex.slug}] {result.summary}")
    for line in result.details:
        print(f"  - {line}")

    if result.passed:
        mark_completed(ex.slug)
        return 0
    return 1


def cmd_hint(args: argparse.Namespace) -> int:
    ex = get_exercise(args.slug)
    if ex is None:
        print(f"Exercise not found: {args.slug}", file=sys.stderr)
        return 1

    if args.reset:
        reset_hints(ex.slug)
        print(f"Hint progress reset for {ex.slug}.")
        return 0

    hints = ex.hints_te if args.te else ex.hints_en
    mistake = ex.common_mistake_te if args.te else ex.common_mistake_en

    idx = next_hint_index(ex.slug, len(hints))
    print(f"Hint {idx + 1}/{len(hints)}: {hints[idx]}")

    if idx + 1 >= len(hints):
        label = "సాధారణ తప్పు (Common mistake)" if args.te else "Common mistake"
        print(f"\n{label}: {mistake}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="telugu-code-lab",
        description="Bilingual (Telugu + English) auto-graded Python and SQL practice CLI.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List available exercises with completion status.")
    p_list.add_argument("--track", choices=VALID_TRACKS, help="Filter by track.")
    p_list.add_argument("--difficulty", choices=VALID_DIFFICULTIES, help="Filter by difficulty.")
    p_list.add_argument("--te", action="store_true", help="Show Telugu titles.")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser("show", help="Display an exercise problem statement.")
    p_show.add_argument("slug", help="Exercise slug (e.g., kirana-shop-bill).")
    p_show.add_argument("--te", action="store_true", help="Display the Telugu version.")
    p_show.set_defaults(func=cmd_show)

    p_check = sub.add_parser("check", help="Check your Python or SQL solution file.")
    p_check.add_argument("slug", help="Exercise slug.")
    p_check.add_argument("file", help="Path to your solution file (.py or .sql).")
    p_check.add_argument(
        "--timeout",
        type=int,
        default=DEFAULT_TIMEOUT_SECONDS,
        help=f"Timeout in seconds for Python submissions (default: {DEFAULT_TIMEOUT_SECONDS}).",
    )
    p_check.set_defaults(func=cmd_check)

    p_hint = sub.add_parser("hint", help="Reveal hints one at a time for an exercise.")
    p_hint.add_argument("slug", help="Exercise slug.")
    p_hint.add_argument("--te", action="store_true", help="Show hints in Telugu.")
    p_hint.add_argument("--reset", action="store_true", help="Reset revealed hints counter.")
    p_hint.set_defaults(func=cmd_hint)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
