# Cricket Scorecard Top Scorer and Strike Rate

Your college cricket club records batting entries from a weekend tournament. A single player can appear multiple times (for example, once per innings). You need to aggregate each player's stats and find the top scorer.

## Task

Write a function `top_scorer(innings)` where `innings` is a list of dictionaries, each containing:
- `"name"`: player name (`str`)
- `"runs"`: runs scored (`int`)
- `"balls"`: balls faced (`int`)

Return a dictionary for the top batter:
```python
{"name": str, "runs": int, "strike_rate": float}
```
where `strike_rate = round((total_runs / total_balls) * 100, 2)` (or `0.0` if `total_balls == 0`).

### Tie-Breaking Rules
1. Highest total `runs`
2. Highest `strike_rate`
3. Alphabetically earliest `name`

## Edge Cases to Handle

- An empty list (`[]`) returns `None`.
- A player with `0` balls faced has `strike_rate == 0.0` (do not crash with `ZeroDivisionError`).
- Multiple entries for the same player must be summed together before ranking.
