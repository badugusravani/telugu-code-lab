# College Club Membership Set Operations

A college has two student clubs: a **Coding Club** and a **Robotics Club**. Some students joined both clubs, some joined only one, and the club secretaries' lists may contain the same name more than once by mistake.

## Task

Write a function `club_membership(coding_club, robotics_club)` where both arguments are lists of student names (strings).

Return a dictionary with these four keys, each holding a **sorted list** of names with duplicates removed:

- `"both"` — students who are in **both** clubs
- `"only_coding"` — students who are in the Coding Club **only**
- `"only_robotics"` — students who are in the Robotics Club **only**
- `"either"` — students who are in **at least one** club

## Example

```python
club_membership(
    ["Ananya", "Ravi", "Sneha", "Ravi"],
    ["Sneha", "Kiran", "Ananya"],
)
# {
#     "both": ["Ananya", "Sneha"],
#     "only_coding": ["Ravi"],
#     "only_robotics": ["Kiran"],
#     "either": ["Ananya", "Kiran", "Ravi", "Sneha"],
# }
```

## Edge Cases to Handle

- Duplicate names in a list count only once.
- An empty list means that club has no members yet.
- If the clubs share no students, `"both"` is an empty list.
- Every returned list must be sorted alphabetically so the result is deterministic.
