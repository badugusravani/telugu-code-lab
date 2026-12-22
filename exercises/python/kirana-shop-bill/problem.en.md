# Kirana Shop Bill Total with Discount

Raju runs a small neighborhood kirana shop. When a customer buys items, he gives a festival discount based on the subtotal:

- If the subtotal is **1000 or more**, apply a **10% discount**.
- Else if the subtotal is **500 or more**, apply a **5% discount**.
- Otherwise, **no discount** (0%).

## Task

Write a function `calculate_bill(items)` where `items` is a list of `(price, quantity)` tuples (for example, `[(60, 5), (120, 2)]`).

Return the final payable bill rounded to **2 decimal places**.

## Example

```python
calculate_bill([(250, 2), (100, 1)])  # subtotal = 600 -> 5% off -> 570.0
```

## Edge Cases to Handle

- An empty cart (`[]`) returns `0.0`.
- Exact threshold values (`500` and `1000`) qualify for their respective discount tiers.
- Negative price or negative quantity should raise a `ValueError`.
