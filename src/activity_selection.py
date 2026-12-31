"""Task C: activity selection with three different greedy rules."""

Activity = tuple[str, int, int]  # (name, start, end)

ACTIVITIES: list[Activity] = [
    ("A", 1, 4),
    ("B", 3, 5),
    ("C", 0, 6),
    ("D", 5, 7),
    ("E", 3, 9),
    ("F", 5, 9),
    ("G", 6, 10),
    ("H", 8, 11),
    ("I", 8, 12),
    ("J", 2, 14),
    ("K", 12, 16),
]

RULES = {
    "end": "Earliest end time",
    "start": "Earliest start time",
    "duration": "Shortest duration",
}


def overlaps(first: Activity, second: Activity) -> bool:
    """Two activities clash unless one ends before (or when) the other starts."""
    return first[1] < second[2] and second[1] < first[2]


def select_activities(activities: list[Activity], rule: str) -> list[Activity]:
    """Sort by the rule, then keep each activity that does not clash with a chosen one."""
    if rule == "end":
        ordered = sorted(activities, key=lambda x: x[2])
    elif rule == "start":
        ordered = sorted(activities, key=lambda x: x[1])
    elif rule == "duration":
        ordered = sorted(activities, key=lambda x: x[2] - x[1])
    else:
        raise ValueError(f"Unknown rule: {rule!r}. Use one of {list(RULES)}")

    selected: list[Activity] = []

    for activity in ordered:
        if not any(overlaps(activity, chosen) for chosen in selected):
            selected.append(activity)

    return selected
