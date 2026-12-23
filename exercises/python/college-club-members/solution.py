"""Reference solution for college-club-members."""


def club_membership(
    coding_club: list[str], robotics_club: list[str]
) -> dict[str, list[str]]:
    """Compare Coding Club and Robotics Club member lists.

    Returns a dict with sorted, duplicate-free lists for students in
    both clubs, only one club, or at least one club.
    """
    coding = set(coding_club)
    robotics = set(robotics_club)

    return {
        "both": sorted(coding & robotics),
        "only_coding": sorted(coding - robotics),
        "only_robotics": sorted(robotics - coding),
        "either": sorted(coding | robotics),
    }
