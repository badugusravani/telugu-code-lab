"""Tests for hostel-mess-split."""

from solution import split_expenses


def test_balanced_split():
    result = split_expenses({"Kiran": 300, "Sita": 100, "Ravi": 200})
    assert result == {"Kiran": 100.0, "Sita": -100.0, "Ravi": 0.0}


def test_empty_dict():
    assert split_expenses({}) == {}


def test_single_friend():
    assert split_expenses({"Anu": 150}) == {"Anu": 0.0}


def test_uneven_rounding():
    result = split_expenses({"A": 100, "B": 0, "C": 0})
    assert result == {"A": 66.67, "B": -33.33, "C": -33.33}


def test_all_paid_equal():
    assert split_expenses({"X": 250, "Y": 250}) == {"X": 0.0, "Y": 0.0}
