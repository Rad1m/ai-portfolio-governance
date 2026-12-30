"""Compare small portfolios of independent proposals using fictional data."""

import argparse
import csv
from dataclasses import dataclass
from decimal import Decimal as D
from itertools import combinations
from pathlib import Path

DEFAULT_DATA = Path(__file__).with_name("portfolio.csv")


@dataclass(frozen=True)
class Proposal:
    key: str
    title: str
    route: str
    score: int
    weeks: int
    build: int
    run: int
    full_value: D
    adoption: D

    @property
    def net(self):
        return self.full_value * self.adoption - self.build - self.run

    @property
    def break_even(self):
        return (self.build + self.run) / self.full_value


def read_proposals(path=DEFAULT_DATA):
    items = []
    with open(path, encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            key = row["id"].strip()
            if not key or any(p.key == key for p in items):
                raise ValueError("A unique, nonempty ID is required for each proposal")
            ratings = [int(row[x]) for x in ("fit", "evidence", "urgency")]
            if any(x not in range(1, 6) for x in ratings):
                raise ValueError(f"{key}: ratings must be 1 to 5")
            fit, evidence, urgency = ratings
            score = 8 * fit + 8 * evidence + 4 * urgency
            weeks, build, run, cases, minutes, rate = (
                int(row[x]) for x in ("weeks", "build_chf", "run_chf",
                                      "annual_cases", "net_minutes", "rate_chf")
            )
            adoption = D(row["adoption"])
            if min(weeks, cases, minutes, rate) <= 0 or min(build, run) < 0:
                raise ValueError(f"{key}: check volumes, costs and effort")
            if not adoption.is_finite() or not 0 <= adoption <= 1:
                raise ValueError(f"{key}: adoption must be a fraction from 0 to 1")
            if row["reuse"] not in ("yes", "no"):
                raise ValueError(f"{key}: set reuse to yes or no")
            if not row["owner"].strip():
                route = "Find owner"
            elif row["reuse"] == "yes":
                route = "Reuse"
            elif score < 70:
                route = "Rework"
            else:
                route = "Consider"
            items.append(Proposal(key, row["initiative"], route, score, weeks, build,
                                  run, D(cases * minutes * rate) / 60, adoption))
    return items


def compare(items, weeks=8, budget=80000):
    eligible = [p for p in items if p.route == "Consider" and p.net > 0]
    if len(eligible) > 16:
        raise ValueError("Limit this exercise to 16 eligible proposals")
    choices = []
    for size in range(len(eligible) + 1):
        for group in combinations(eligible, size):
            cost = sum(p.build for p in group)
            effort = sum(p.weeks for p in group)
            if cost <= budget and effort <= weeks:
                ids = "+".join(p.key for p in group) or "None"
                choices.append((ids, effort, cost, sum(p.net for p in group)))
    return sorted(choices, key=lambda x: (-x[3], x[2], x[1], x[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--weeks", type=int, default=8)
    parser.add_argument("--budget", type=int, default=80000)
    args = parser.parse_args()
    try:
        if min(args.weeks, args.budget) < 0:
            raise ValueError("Capacity and budget must be nonnegative")
        items = read_proposals(args.file)
        choices = compare(items, args.weeks, args.budget)
    except (ValueError, ArithmeticError, KeyError, OSError) as exc:
        parser.error(str(exc))
    print("ID   Score  Route        Break-even adoption    Proposal")
    for p in items:
        threshold = f"{p.break_even:.1%}" if p.route == "Consider" else "—"
        print(f"{p.key:<4} {p.score:>4}   {p.route:<12} {threshold:>12}           {p.title}")
    print(f"\nLimit: {args.weeks} specialist-weeks and CHF {args.budget:,} build spend")
    print("Choice       Weeks     Build CHF     Net capacity value CHF")
    for ids, effort, cost, net in choices:
        print(f"{ids:<12} {effort:>5} {cost:>13,} {net:>26,.0f}")


if __name__ == "__main__":
    main()
