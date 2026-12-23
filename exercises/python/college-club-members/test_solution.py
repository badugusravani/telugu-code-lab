"""Tests for college-club-members."""

from solution import club_membership


def test_example_from_problem():
    result = club_membership(
        ["Ananya", "Ravi", "Sneha", "Ravi"],
        ["Sneha", "Kiran", "Ananya"],
    )
    assert result == {
        "both": ["Ananya", "Sneha"],
        "only_coding": ["Ravi"],
        "only_robotics": ["Kiran"],
        "either": ["Ananya", "Kiran", "Ravi", "Sneha"],
    }


def test_duplicates_counted_once():
    result = club_membership(["Ravi", "Ravi", "Ravi"], ["Ravi", "Ravi"])
    assert result["both"] == ["Ravi"]
    assert result["either"] == ["Ravi"]
    assert result["only_coding"] == []
    assert result["only_robotics"] == []


def test_disjoint_clubs():
    result = club_membership(["Ananya", "Ravi"], ["Kiran", "Sneha"])
    assert result["both"] == []
    assert result["only_coding"] == ["Ananya", "Ravi"]
    assert result["only_robotics"] == ["Kiran", "Sneha"]
    assert result["either"] == ["Ananya", "Kiran", "Ravi", "Sneha"]


def test_empty_lists():
    result = club_membership([], [])
    assert result == {
        "both": [],
        "only_coding": [],
        "only_robotics": [],
        "either": [],
    }


def test_one_club_empty():
    result = club_membership(["Sneha", "Ananya"], [])
    assert result["both"] == []
    assert result["only_coding"] == ["Ananya", "Sneha"]
    assert result["only_robotics"] == []
    assert result["either"] == ["Ananya", "Sneha"]


def test_identical_clubs():
    result = club_membership(["Ravi", "Ananya"], ["Ananya", "Ravi"])
    assert result["both"] == ["Ananya", "Ravi"]
    assert result["only_coding"] == []
    assert result["only_robotics"] == []
    assert result["either"] == ["Ananya", "Ravi"]
