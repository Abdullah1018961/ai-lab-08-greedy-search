from itertools import combinations

import pytest

from activity_selection import ACTIVITIES, overlaps, select_activities


def names(activities):
    return [activity[0] for activity in activities]


# Values printed in the lab notebook
@pytest.mark.parametrize(
    "rule, expected",
    [
        ("end", ["A", "D", "H", "K"]),
        ("start", ["C", "G", "K"]),
        ("duration", ["B", "D", "H", "K"]),
    ],
)
def test_matches_lab_output(rule, expected):
    assert names(select_activities(ACTIVITIES, rule)) == expected


def test_no_set_of_five_activities_fits():
    """Checks by brute force that 4, the earliest-end-time answer, is the maximum."""
    for group in combinations(ACTIVITIES, 5):
        assert any(overlaps(a, b) for a, b in combinations(group, 2))


@pytest.mark.parametrize("rule", ["end", "start", "duration"])
def test_chosen_activities_never_overlap(rule):
    chosen = select_activities(ACTIVITIES, rule)
    assert not any(overlaps(a, b) for a, b in combinations(chosen, 2))


def test_duration_rule_accepts_an_earlier_activity_that_fits():
    """The short one is picked first, and the long one before it still fits."""
    activities = [("long", 0, 4), ("short", 5, 6)]
    assert names(select_activities(activities, "duration")) == ["short", "long"]


def test_shortest_duration_is_not_always_best():
    activities = [("left", 0, 5), ("middle", 4, 7), ("right", 6, 11)]
    assert len(select_activities(activities, "duration")) == 1
    assert len(select_activities(activities, "end")) == 2


def test_input_list_is_not_changed():
    before = ACTIVITIES.copy()
    select_activities(ACTIVITIES, "duration")
    assert ACTIVITIES == before


def test_empty_list_and_unknown_rule():
    assert select_activities([], "end") == []
    with pytest.raises(ValueError):
        select_activities(ACTIVITIES, "longest")
