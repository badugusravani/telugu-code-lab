# Clean Student Name List

A college exam attendance sheet has messy student names typed by different volunteers. Some names have extra spaces at the start or end, multiple spaces or tabs in the middle, mixed uppercase/lowercase letters, and even a few completely blank entries.

## Task

Write a function `clean_student_names(names)` that accepts a list of raw name strings and returns a **new list** of cleaned names where:

- Leading and trailing whitespace is removed.
- Any repeated spaces or tabs inside a name are collapsed to a single space (`" "`).
- Each word is formatted in Title Case (first letter uppercase, remaining letters lowercase).
- Empty or whitespace-only entries are skipped (not included in the returned list).
- The original order of valid names is preserved, and the input list is not modified.

## Example

```python
clean_student_names([
    "  ravi   kumar  ",
    "ANANYA\tDEVI",
    "   ",
    "sneha\t  reddy ",
    "",
])
# ["Ravi Kumar", "Ananya Devi", "Sneha Reddy"]
```

## Edge Cases to Handle

- An empty input list (`[]`) returns an empty list (`[]`).
- Entries containing only spaces or tabs (e.g., `"   "`, `"\t\t"`) are ignored.
- Empty strings (`""`) are ignored.
- A list containing only blank entries returns `[]`.
- Single-word names (e.g., `"  kIRAN "`) work cleanly and become `"Kiran"`.
