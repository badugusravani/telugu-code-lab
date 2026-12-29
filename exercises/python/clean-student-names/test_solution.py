"""Tests for clean-student-names."""

from solution import clean_student_names


def test_example_from_problem():
    raw = [
        "  ravi   kumar  ",
        "ANANYA\tDEVI",
        "   ",
        "sneha\t  reddy ",
        "",
    ]
    assert clean_student_names(raw) == [
        "Ravi Kumar",
        "Ananya Devi",
        "Sneha Reddy",
    ]


def test_empty_list():
    assert clean_student_names([]) == []


def test_only_blank_and_whitespace_entries():
    assert clean_student_names(["", "   ", "\t\t", " \n "]) == []


def test_single_word_and_mixed_case():
    assert clean_student_names(["  kIRAN ", "mahesh", "PRIYA\t"]) == [
        "Kiran",
        "Mahesh",
        "Priya",
    ]


def test_preserves_input_list_and_order():
    raw = ["  zoya  ali ", "  arjun rao"]
    snapshot = list(raw)
    result = clean_student_names(raw)
    assert result == ["Zoya Ali", "Arjun Rao"]
    assert raw == snapshot
