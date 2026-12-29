"""Reference solution for clean-student-names."""


def clean_student_names(names: list[str]) -> list[str]:
    """Clean messy student names into consistent Title Case.

    Removes leading/trailing whitespace, collapses inner spaces or tabs
    into a single space, skips blank entries, and preserves order.
    """
    cleaned: list[str] = []
    for raw_name in names:
        parts = raw_name.split()
        if not parts:
            continue
        cleaned.append(" ".join(parts).title())
    return cleaned
