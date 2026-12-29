"""Reference solution for upi-wallet-account."""


class WalletAccount:
    """A simple UPI wallet account with minimum balance and daily limit rules."""

    def __init__(
        self,
        owner: str,
        balance: float = 0.0,
        min_balance: float = 100.0,
        daily_limit: float = 5000.0,
    ) -> None:
        """Initialize the wallet account and validate starting parameters."""
        cleaned_owner = owner.strip() if isinstance(owner, str) else ""
        if not cleaned_owner:
            raise ValueError("Owner name must be a non-empty string.")
        if min_balance < 0:
            raise ValueError("Minimum balance cannot be negative.")
        if daily_limit <= 0:
            raise ValueError("Daily limit must be greater than zero.")
        if balance < min_balance:
            raise ValueError(
                f"Initial balance cannot be less than minimum balance ({min_balance})."
            )

        self.owner: str = cleaned_owner
        self.balance: float = float(balance)
        self.min_balance: float = float(min_balance)
        self.daily_limit: float = float(daily_limit)
        self.spent_today: float = 0.0
        self.transactions: list[dict[str, str | float]] = []

    def deposit(self, amount: float, note: str = "Deposit") -> float:
        """Add funds to the wallet and record the transaction."""
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        amount_float = float(amount)
        self.balance += amount_float
        self.transactions.append(
            {
                "type": "deposit",
                "amount": amount_float,
                "note": note,
                "balance_after": self.balance,
            }
        )
        return self.balance

    def withdraw(self, amount: float, note: str = "Payment") -> float:
        """Withdraw funds if balance, minimum balance, and daily limit allow."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        if self.balance - amount < self.min_balance:
            raise ValueError(
                f"Balance cannot drop below minimum balance ({self.min_balance})."
            )
        if self.spent_today + amount > self.daily_limit:
            raise ValueError(
                f"Withdrawal exceeds daily limit ({self.daily_limit})."
            )

        amount_float = float(amount)
        self.balance -= amount_float
        self.spent_today += amount_float
        self.transactions.append(
            {
                "type": "withdraw",
                "amount": amount_float,
                "note": note,
                "balance_after": self.balance,
            }
        )
        return self.balance

    def reset_daily_limit(self) -> None:
        """Reset today's spending tracker back to zero."""
        self.spent_today = 0.0
