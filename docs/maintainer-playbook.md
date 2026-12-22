# Maintainer Playbook

This playbook guides `@badugusravani` through reviewing PRs, maintaining quality, and tracking genuine unique external contributors.

## Legitimacy Rules (Non-Negotiable)

- Every merged PR must add genuine, useful value (a complete, tested exercise, meaningful CLI/validator improvement, or substantial doc/translation improvement).
- No name-only, typo-only, whitespace, or badge PRs; no splitting one change into multiple PRs.
- One real person = one GitHub account = one counted contributor.
- External contributors fork and open PRs normally — do **not** grant write/collaborator access before merge.
- No "PR for PR" exchanges, no paying/bribing for PRs, no coordinated bulk merges on one day.
- Merge each PR as it genuinely passes CI and review, spread naturally over the project period.
- Only **merged PRs verified live on GitHub** count toward the goal (`25` buffer / `30` target).

## PR Review Checklist

For every incoming PR, check every item before approving/merging:

1. **CI is green:** `ruff`, `validate_exercises.py`, and `pytest` all pass.
2. **Originality:** Problem scenario and dataset are original (not copied from LeetCode, HackerRank, courses, or other repos).
3. **Bilingual quality:** Both `problem.en.md` and `problem.te.md` are clear, natural, and use proper Telugu script. No leftover placeholders.
4. **Solution quality:** Readable, idiomatic, and directly solves the prompt.
5. **Edge cases:** Tests (Python) or schema + seed data + `expected_result` (SQL) include normal cases and **at least 2 edge cases**.
6. **Hints & common mistake:** At least 2 hints and 1 common mistake explanation in **both** English and Telugu.
7. **Privacy:** Fictional data only — zero real phone numbers, emails, Aadhaar/PAN, or credentials.
8. **AI disclosure:** Honest checkbox and note in the PR template.
9. **Understanding check:** When unsure, ask one friendly, specific question in review (e.g., *"Why did you handle `balls == 0` before dividing?"* or *"What happens if two rows tie on the sort column?"*).

## Merging & Recognition

1. Squash-and-merge (or merge commit) only after all checklist items pass and the contributor has replied to any review questions.
2. Thank the contributor in the PR comment.
3. Update `docs/contributor-tracker.csv` with username, PR URL, exercise slug, and merge date.
4. Add `@username` to the **Contributors** section of `README.md` and run `python3 tools/build_index.py` (or batch periodically).
5. **Release milestones:**
   - `v0.1.0` once 10 exercises are merged
   - `v0.2.0` once 25+ exercises are merged

## Progress Reporting Format

Verify counts live on GitHub before reporting:

```
Unique external contributors merged: X/30 (buffer target 25) | Open PRs: N | Claimed issues: N | Blocked: ... | Next: ...
```

## Diagnosing Stalls

If pace falls below ~8 unique merged contributors per week after launch:
- Check if issues are too hard -> highlight more `easy` issues or clarify acceptance criteria.
- Check if reviews are slow -> reply within 24–48 hours with clear, encouraging feedback.
- Check if outreach is weak -> post more Telugu Shorts teaching a concept and linking to unclaimed issues, or host a short live doubt-clearing session.
- **Never** fix a stall by lowering the quality bar or manufacturing PRs.
