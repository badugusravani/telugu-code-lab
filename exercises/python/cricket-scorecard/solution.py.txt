"""Reference solution for cricket-scorecard."""


def top_scorer(innings: list[dict[str, str | int]]) -> dict[str, str | int | float] | None:
    """Aggregate batting innings and return the top scorer with strike rate."""
    if not innings:
        return None

    totals: dict[str, list[int]] = {}
    for entry in innings:
        name = str(entry["name"])
        runs = int(entry["runs"])
        balls = int(entry["balls"])
        if name not in totals:
            totals[name] = [0, 0]
        totals[name][0] += runs
        totals[name][1] += balls

    ranked: list[dict[str, str | int | float]] = []
    for name, (runs, balls) in totals.items():
        strike_rate = round((runs / balls) * 100, 2) if balls > 0 else 0.0
        ranked.append({"name": name, "runs": runs, "strike_rate": strike_rate})

    ranked.sort(key=lambda p: (-int(p["runs"]), -float(p["strike_rate"]), str(p["name"])))
    return ranked[0]
