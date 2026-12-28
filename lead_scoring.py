"""Lead scoring demo: clean the leads, score them and choose the next step.

The steps match workflow.json. The five clue scores are sample values that
stand in for the Gemini output.
"""

# How much each clue counts. The weights add up to 1.
WEIGHTS = {"budget": 0.30, "urgency": 0.25, "fit": 0.20, "engagement": 0.15, "intent": 0.10}
NEXT_STEP = {"HOT": "book a meeting", "WARM": "send a reply", "COLD": "send a thank-you"}

# Made-up leads: phone, then the clue scores in the same order as WEIGHTS
LEADS = [
    ("910000000001", (80, 90, 70, 60, 50)),
    ("910000000002", (50, 40, 60, 50, 40)),
    ("910000000003", (20, 10, 40, 30, 20)),
    ("910000000001", (80, 90, 70, 60, 50)),
    ("", (90, 90, 90, 90, 90)),
]


def clean(leads):
    """Drop leads with no phone number, and keep each phone number once."""
    seen = set()
    for phone, clues in leads:
        if phone and phone not in seen:
            seen.add(phone)
            yield phone, clues


def weighted_score(clues):
    """Combine the five clue scores (0 to 100) into one score."""
    return round(sum(weight * clue for weight, clue in zip(WEIGHTS.values(), clues)), 1)


def level_for(score):
    if score >= 60:
        return "HOT"
    if score >= 40:
        return "WARM"
    return "COLD"


def run(leads):
    """Return one row for each valid lead."""
    rows = []
    for phone, clues in clean(leads):
        score = weighted_score(clues)
        level = level_for(score)
        rows.append({"phone": phone, "score": score, "level": level, "next": NEXT_STEP[level]})
    return rows


if __name__ == "__main__":
    for row in run(LEADS):
        print(f"{row['phone']}  {row['score']:<6}{row['level']:<6}{row['next']}")
