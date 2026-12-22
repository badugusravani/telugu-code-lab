"""Tests for kirana-shop-bill."""

from solution import calculate_bill


def test_no_discount():
    assert calculate_bill([(50, 4), (30, 3)]) == 290.0


def test_five_percent_discount():
    assert calculate_bill([(250, 2), (100, 1)]) == 570.0


def test_ten_percent_discount():
    assert calculate_bill([(400, 3)]) == 1080.0


def test_exact_thresholds():
    assert calculate_bill([(500, 1)]) == 475.0
    assert calculate_bill([(250, 4)]) == 900.0


def test_empty_cart():
    assert calculate_bill([]) == 0.0


def test_decimal_rounding():
    assert calculate_bill([(33.33, 3)]) == 99.99


def test_negative_values_raise():
    try:
        calculate_bill([(-10, 2)])
    except ValueError:
        return
    raise AssertionError("Expected ValueError for negative price")
