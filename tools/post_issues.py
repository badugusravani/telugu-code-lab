#!/usr/bin/env python3
"""Parse docs/issue-backlog.md and post the 30 good-first-issue drafts via GitHub CLI (gh).

Usage:
    python3 tools/post_issues.py --dry-run    # Preview all 30 issues without posting
    python3 tools/post_issues.py --post       # Actually create labels and post issues
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
BACKLOG_PATH = REPO_ROOT / "docs" / "issue-backlog.md"

COMMON_NOTE = (
    "\n\n---\n**Integrity note:** Please write, test, and understand your own original solution "
    "using fictional data only. AI assistance is permitted only if you understand every line, "
    "test it locally, verify the Telugu wording, and disclose it honestly in the PR template.\n"
    "Comment on this issue to claim it (one open exercise PR per contributor at a time)."
)

LABELS = [
    ("good first issue", "7057ff", "Beginner-friendly bilingual exercise task"),
    ("python", "3572A5", "Python track exercise"),
    ("sql", "e38c00", "SQL track exercise"),
    ("easy", "0e8a16", "Easy difficulty"),
    ("medium", "fbca04", "Medium difficulty"),
    ("hard", "d93f0b", "Hard difficulty"),
    ("help wanted", "008672", "Extra attention or contributor help welcome"),
]

ISSUE_HEADER_RE = re.compile(r"^###\s+(\d+)\.\s+`([^`]+)`\s*$", re.MULTILINE)
LABELS_RE = re.compile(r"^- \*\*Labels:\*\*\s*(.+)$", re.MULTILINE)


def parse_backlog(path: Path = BACKLOG_PATH) -> list[dict[str, object]]:
    text = path.read_text(encoding="utf-8")
    matches = list(ISSUE_HEADER_RE.finditer(text))
    issues: list[dict[str, object]] = []

    for i, match in enumerate(matches):
        num = int(match.group(1))
        title = match.group(2).strip()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body_raw = text[start:end].split("\n## ", 1)[0].strip()

        labels_match = LABELS_RE.search(body_raw)
        if labels_match:
            labels = re.findall(r"`([^`]+)`", labels_match.group(1))
        else:
            labels = ["good first issue"]

        body = body_raw + COMMON_NOTE
        issues.append({"number": num, "title": title, "labels": labels, "body": body})

    return issues


def ensure_labels(repo: str) -> None:
    for name, color, desc in LABELS:
        subprocess.run(
            [
                "gh",
                "label",
                "create",
                name,
                "--repo",
                repo,
                "--color",
                color,
                "--description",
                desc,
                "--force",
            ],
            check=True,
        )


def post_issues(repo: str, issues: list[dict[str, object]]) -> None:
    ensure_labels(repo)
    for item in issues:
        cmd = [
            "gh",
            "issue",
            "create",
            "--repo",
            repo,
            "--title",
            str(item["title"]),
            "--body",
            str(item["body"]),
        ]
        for label in item["labels"]:  # type: ignore[union-attr]
            cmd.extend(["--label", str(label)])
        print(f"Posting #{item['number']}: {item['title']}")
        subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Post Telugu Code Lab backlog issues via gh CLI.")
    parser.add_argument(
        "--repo",
        default="badugusravani/telugu-code-lab",
        help="Target GitHub repo (default: badugusravani/telugu-code-lab)",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="Print parsed issues without posting.")
    mode.add_argument("--post", action="store_true", help="Create labels and post all 30 issues.")
    args = parser.parse_args()

    issues = parse_backlog()
    if len(issues) != 30:
        print(f"Warning: expected 30 issues, parsed {len(issues)}.", file=sys.stderr)

    if args.dry_run:
        for item in issues:
            print(f"{item['number']:>2}. {item['title']}  labels={item['labels']}")
        print(f"\nDry run complete: {len(issues)} issue(s) parsed.")
        return 0

    post_issues(args.repo, issues)
    print(f"\nDone: posted {len(issues)} issue(s) to {args.repo}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
