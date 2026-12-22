"""Reference solution for kirana-shop-bill."""


def calculate_bill(items: list[tuple[float, int]]) -> float:
    """Return final kirana bill after applying tier discount, rounded to 2 decimals."""
    subtotal = 0.0
    for price, quantity in items:
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity must be non-negative.")
        subtotal += price * quantity

    if subtotal >= 1000:
        discount_rate = 0.10
    elif subtotal >= 500:
        discount_rate = 0.05
    else:
        discount_rate = 0.0

    final_total = subtotal * (1 - discount_rate)
    return round(final_total, 2)
