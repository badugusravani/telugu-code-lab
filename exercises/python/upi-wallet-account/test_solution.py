"""Tests for upi-wallet-account."""

from solution import WalletAccount


def _assert_raises_value_error(func, *args, **kwargs) -> None:
    """Assert that calling func raises ValueError using stdlib only."""
    try:
        func(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(
        f"Expected ValueError from {func.__name__}{args}, but none was raised."
    )


def test_normal_deposit_and_withdraw_flow():
    wallet = WalletAccount("  Ravi  ", balance=1000.0, min_balance=100.0, daily_limit=800.0)
    assert wallet.owner == "Ravi"
    assert wallet.deposit(500.0, "Pocket money") == 1500.0
    assert wallet.withdraw(300.0, "Bus pass") == 1200.0
    assert wallet.spent_today == 300.0
    assert len(wallet.transactions) == 2
    assert wallet.transactions[0] == {
        "type": "deposit",
        "amount": 500.0,
        "note": "Pocket money",
        "balance_after": 1500.0,
    }
    assert wallet.transactions[1] == {
        "type": "withdraw",
        "amount": 300.0,
        "note": "Bus pass",
        "balance_after": 1200.0,
    }


def test_zero_and_negative_amounts_do_not_change_state():
    wallet = WalletAccount("Sita", balance=500.0, min_balance=100.0, daily_limit=500.0)

    for bad_amount in (0, -50):
        _assert_raises_value_error(wallet.deposit, bad_amount)
        _assert_raises_value_error(wallet.withdraw, bad_amount)

    assert wallet.balance == 500.0
    assert wallet.spent_today == 0.0
    assert wallet.transactions == []


def test_insufficient_balance():
    wallet = WalletAccount("Kiran", balance=500.0, min_balance=0.0, daily_limit=1000.0)
    _assert_raises_value_error(wallet.withdraw, 600.0)
    assert wallet.balance == 500.0
    assert wallet.transactions == []


def test_minimum_balance_check():
    wallet = WalletAccount("Ananya", balance=300.0, min_balance=100.0, daily_limit=1000.0)
    _assert_raises_value_error(wallet.withdraw, 250.0)
    # Withdrawing exactly down to min_balance is allowed.
    assert wallet.withdraw(200.0, "Books") == 100.0
    assert len(wallet.transactions) == 1


def test_daily_limit_and_reset():
    wallet = WalletAccount("Arjun", balance=2000.0, min_balance=100.0, daily_limit=500.0)
    assert wallet.withdraw(300.0, "Lunch") == 1700.0
    _assert_raises_value_error(wallet.withdraw, 250.0, "Snacks")
    assert wallet.balance == 1700.0
    assert wallet.spent_today == 300.0
    wallet.reset_daily_limit()
    assert wallet.withdraw(250.0, "Next day") == 1450.0
    assert wallet.spent_today == 250.0


def test_invalid_initialization():
    _assert_raises_value_error(WalletAccount, "   ", balance=500.0)
    _assert_raises_value_error(WalletAccount, "Meena", balance=50.0, min_balance=100.0)
    _assert_raises_value_error(WalletAccount, "Meena", balance=200.0, min_balance=-10.0)
    _assert_raises_value_error(WalletAccount, "Meena", balance=200.0, daily_limit=0.0)
