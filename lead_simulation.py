"""How often does an imperfect AI score send a lead to the wrong branch?

Five clues, each from 0 to 100, are combined with fixed weights. The AI score is
the true score plus a random error. The simulation compares the two classes.
"""
import argparse
import random

WEIGHTS = {"budget": 0.30, "urgency": 0.25, "fit": 0.20, "engagement": 0.15, "intent": 0.10}
CLASSES = ("HOT", "WARM", "COLD")


def score(clues):
    return sum(WEIGHTS[name] * clues[name] for name in WEIGHTS)


def classify(value):
    if value >= 60:
        return "HOT"
    return "WARM" if value >= 40 else "COLD"


def simulate(leads=10_000, error=6.0, seed=13):
    """Return {true class: {AI class: count}}."""
    rng = random.Random(seed)
    table = {t: {a: 0 for a in CLASSES} for t in CLASSES}
    for _ in range(leads):
        true = score({name: rng.uniform(0, 100) for name in WEIGHTS})
        table[classify(true)][classify(true + rng.gauss(0, error))] += 1
    return table


def accuracy(table):
    total = sum(sum(row.values()) for row in table.values())
    return sum(table[c][c] for c in CLASSES) / total


def average_wait(leads_per_hour, seconds_per_lead=8.0):
    """Average seconds in the system for a single-server queue (M/M/1)."""
    capacity = 3600 / seconds_per_lead
    if leads_per_hour >= capacity:
        return float("inf")
    return 3600 / (capacity - leads_per_hour)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--leads", type=int, default=10_000)
    parser.add_argument("--error", type=float, default=6.0, help="AI error in points")
    parser.add_argument("--seed", type=int, default=13)
    args = parser.parse_args()

    table = simulate(args.leads, args.error, args.seed)
    print(f"{args.leads:,} leads, AI error {args.error:g} points")
    print(f"Correct class: {accuracy(table):.1%}\n")
    print(f"{'True class':<12}" + "".join(f"{'to ' + c:>10}" for c in CLASSES))
    for true, row in table.items():
        total = sum(row.values())
        print(f"{true:<12}" + "".join(f"{row[c] / total:>10.1%}" for c in CLASSES))

    print("\nAI error   Correct class")
    for error in (0, 2, 4, 6, 8, 10):
        print(f"{error:>8}   {accuracy(simulate(args.leads, error, args.seed)):>13.1%}")

    print("\nLeads an hour   Average seconds in the system (8 s per lead)")
    for rate in (60, 200, 330, 420):
        print(f"{rate:>13}   {average_wait(rate):>10.1f}")


if __name__ == "__main__":
    main()
