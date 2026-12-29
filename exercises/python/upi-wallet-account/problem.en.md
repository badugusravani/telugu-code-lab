# UPI Wallet Account Class (OOP)

Ravi uses a fictional student UPI wallet app to pay for bus passes, tea stalls, and stationery in Hyderabad. To prevent accidental overdrafts and overspending, the wallet enforces a minimum balance, a daily spending limit, and keeps a history of every successful transaction.

## Task

Implement a `WalletAccount` class with the following interface:

### `__init__(self, owner: str, balance: float = 0.0, min_balance: float = 100.0, daily_limit: float = 5000.0)`
- Store `owner` (stripped string), `balance` (float), `min_balance` (float), `daily_limit` (float), `spent_today` (float, starting at `0.0`), and `transactions` (empty list).
- Raise `ValueError` if:
  - `owner` is empty or whitespace-only.
  - `min_balance < 0` or `daily_limit <= 0`.
  - `balance < min_balance`.

### `deposit(self, amount: float, note: str = "Deposit") -> float`
- Raise `ValueError` if `amount <= 0`.
- Add `amount` to `self.balance`.
- Append a dictionary to `self.transactions`:
  ```python
  {"type": "deposit", "amount": float(amount), "note": note, "balance_after": self.balance}
  ```
- Return the updated `self.balance`.

### `withdraw(self, amount: float, note: str = "Payment") -> float`
- Raise `ValueError` if:
  - `amount <= 0`.
  - `amount > self.balance` (insufficient balance).
  - `self.balance - amount < self.min_balance` (minimum balance violation).
  - `self.spent_today + amount > self.daily_limit` (daily spending limit exceeded).
- Subtract `amount` from `self.balance` and add `amount` to `self.spent_today`.
- Append a dictionary to `self.transactions`:
  ```python
  {"type": "withdraw", "amount": float(amount), "note": note, "balance_after": self.balance}
  ```
- Return the updated `self.balance`.

### `reset_daily_limit(self) -> None`
- Reset `self.spent_today` back to `0.0` (called at the start of a new day).

## Example

```python
wallet = WalletAccount("Ravi", balance=1000.0, min_balance=100.0, daily_limit=800.0)
wallet.deposit(500.0, "Pocket money")  # -> 1500.0
wallet.withdraw(300.0, "Bus pass")     # -> 1200.0
len(wallet.transactions)               # -> 2
```

## Edge Cases to Handle

- Zero or negative deposit or withdrawal raises `ValueError` without changing state.
- Withdrawing more than the current balance raises `ValueError`.
- Withdrawing an amount that leaves `balance` strictly below `min_balance` raises `ValueError`.
- Exceeding `daily_limit` across multiple withdrawals raises `ValueError`; calling `reset_daily_limit()` allows spending again.
- Opening an account with `balance < min_balance` or blank `owner` raises `ValueError`.
