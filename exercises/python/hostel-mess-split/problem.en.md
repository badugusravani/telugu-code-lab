# Hostel Mess Expense Split

Four roommates share a hostel mess bill. Each friend records how much money they actually paid during the week. You need to calculate each friend's net balance so they can settle up fairly.

## Task

Write a function `split_expenses(expenses)` where `expenses` is a dictionary mapping each friend's name (`str`) to the amount they paid (`float` or `int`).

Return a dictionary mapping each friend's name to `round(paid - equal_share, 2)`:
- **Positive** value: they overpaid and should **receive** money.
- **Negative** value: they underpaid and **owe** money.
- **0.0**: they paid exactly their share.

## Example

```python
split_expenses({"Kiran": 300, "Sita": 100, "Ravi": 200})
# total = 600, equal share = 200
# -> {"Kiran": 100.0, "Sita": -100.0, "Ravi": 0.0}
```

## Edge Cases to Handle

- An empty dictionary (`{}`) returns `{}`.
- A single friend (`{"Anu": 150}`) returns `{"Anu": 0.0}`.
- Uneven splits (like `100` split among `3` friends) must be rounded to 2 decimal places.
