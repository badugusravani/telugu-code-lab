"""Tests for cricket-scorecard."""

from solution import top_scorer


def test_aggregates_multiple_innings():
    data = [
        {"name": "Sai", "runs": 35, "balls": 25},
        {"name": "Ravi", "runs": 50, "balls": 40},
        {"name": "Sai", "runs": 25, "balls": 15},
    ]
    assert top_scorer(data) == {"name": "Sai", "runs": 60, "strike_rate": 150.0}


def test_empty_innings():
    assert top_scorer([]) is None


def test_tie_broken_by_strike_rate():
    data = [
        {"name": "Arjun", "runs": 40, "balls": 40},
        {"name": "Karthik", "runs": 40, "balls": 25},
    ]
    assert top_scorer(data) == {"name": "Karthik", "runs": 40, "strike_rate": 160.0}


def test_tie_broken_alphabetically():
    data = [
        {"name": "Varun", "runs": 30, "balls": 20},
        {"name": "Ajay", "runs": 30, "balls": 20},
    ]
    assert top_scorer(data) == {"name": "Ajay", "runs": 30, "strike_rate": 150.0}


def test_zero_balls_faced():
    data = [{"name": "Nikhil", "runs": 0, "balls": 0}]
    assert top_scorer(data) == {"name": "Nikhil", "runs": 0, "strike_rate": 0.0}
