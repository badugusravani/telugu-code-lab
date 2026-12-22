"""Reference solution for hostel-mess-split."""


def split_expenses(expenses: dict[str, float]) -> dict[str, float]:
    """Return net balance (paid - equal_share) rounded to 2 decimals for each friend."""
    if not expenses:
        return {}

    total = sum(expenses.values())
    share = total / len(expenses)
    return {name: round(paid - share, 2) for name, paid in expenses.items()}
