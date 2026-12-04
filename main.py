"""Deterministic Roblox breakout forecasting using only snapshot signals."""

import json
import math
import statistics
import sys
from pathlib import Path


def platform_drift(games):
    established = [g for g in games if g["visits"] >= 25000 and g["days_since_release"] >= 14]
    rates = []
    for game in established:
        daily = game["daily_visits"]
        span = max(1, len(daily) - 4)
        rates.append(math.log((sum(daily[-4:]) + 1) / (sum(daily[:4]) + 1)) / span)
    return statistics.median(rates) if rates else 0.0


def game_signals(game, drift):
    daily = game["daily_visits"][-min(game["days_since_release"], len(game["daily_visits"])):]
    logs = [math.log(x + 10) for x in daily]
    n = len(logs)
    slopes = [(logs[j] - logs[i]) / (j - i) for i in range(n) for j in range(i + 1, n)]
    trend = statistics.median(slopes) if slopes else 0.0
    recent = statistics.median(daily[-3:])
    jump = max((logs[i] - logs[i - 1] for i in range(1, n)), default=0.0)
    favorites = game["favorites"] / max(1, game["visits"])
    session = game["avg_session_min"]
    # Very short launches need a prior because their slopes are mostly noise.
    prior = 0.04 + 2 * drift
    trend = (trend * max(0, n - 2) + prior * 4) / (max(0, n - 2) + 4)
    score = math.log((recent + 10) * 30 / (100000 - game["visits"]))
    score += 24 * max(-0.15, min(0.30, trend))
    score += 2 * (favorites - .06) + .025 * (session - 15)
    score -= 40 * max(0.0, .04 - favorites) + .05 * max(0.0, 10 - session)
    score -= 1.8 * max(0.0, 1 - n / 10)
    score -= 3 * max(0.0, jump - 1.0)
    return score


def rank_games(snapshot):
    games = snapshot["games"]
    drift = platform_drift(games)
    if drift < -0.018:
        return []
    scored = sorted(
        ((game_signals(g, drift), g["id"]) for g in games if g["visits"] < 25000),
        key=lambda item: (-item[0], item[1]),
    )
    count = 2 if drift < -0.003 else (10 if drift > .015 else 8)
    threshold = 0.5 if -0.003 <= drift <= .015 else -0.8
    return [identifier for score, identifier in scored[:count] if score >= threshold]


def main():
    if len(sys.argv) >= 2:
        source = Path(sys.argv[1])
        destination = Path(sys.argv[2]) if len(sys.argv) >= 3 else None
    elif Path("/input").is_dir():
        source = next(iter(sorted(Path("/input").glob("*.in"))), None)
        if source is None:
            raise FileNotFoundError("No snapshot in /input")
        destination = Path("/output") / (source.stem + ".out")
    else:
        source = destination = None
    snapshot = json.loads(source.read_text(encoding="utf-8")) if source else json.load(sys.stdin)
    answer = json.dumps({"ranked": rank_games(snapshot)}, separators=(",", ":")) + "\n"
    if destination:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(answer, encoding="utf-8")
    else:
        sys.stdout.write(answer)


if __name__ == "__main__":
    main()
