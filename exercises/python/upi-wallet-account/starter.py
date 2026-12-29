"""Starter code for upi-wallet-account."""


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
        # TODO: Validate owner, min_balance, daily_limit, and initial balance.
        # TODO: Store attributes including spent_today (0.0) and transactions ([]).
        raise NotImplementedError("Implement WalletAccount.__init__")

    def deposit(self, amount: float, note: str = "Deposit") -> float:
        """Add funds to the wallet and record the transaction."""
        # TODO: Validate amount > 0, update balance, append to transactions.
        raise NotImplementedError("Implement WalletAccount.deposit")

    def withdraw(self, amount: float, note: str = "Payment") -> float:
        """Withdraw funds if balance, minimum balance, and daily limit allow."""
        # TODO: Validate amount > 0, sufficient balance, min_balance, and daily_limit.
        # TODO: Update balance and spent_today, then append to transactions.
        raise NotImplementedError("Implement WalletAccount.withdraw")

    def reset_daily_limit(self) -> None:
        """Reset today's spending tracker back to zero."""
        # TODO: Reset spent_today to 0.0.
        raise NotImplementedError("Implement WalletAccount.reset_daily_limit")
