from itertools import combinations_with_replacement

import pytest

from coin_change import greedy_coins


def fewest_coins(coins, amount):
    """Try 0 coins, then 1, then 2 ... until some combination makes the amount."""
    count = 0
    while True:
        for combo in combinations_with_replacement(coins, count):
            if sum(combo) == amount:
                return count
        count += 1


# Values printed in the lab notebook
@pytest.mark.parametrize(
    "coins, amount, expected",
    [
        ([25, 10, 5, 1], 68, [25, 25, 10, 5, 1, 1, 1]),
        ([25, 10, 5, 1], 41, [25, 10, 5, 1]),
        ([25, 10, 5, 1], 99, [25, 25, 25, 10, 10, 1, 1, 1, 1]),
        ([4, 3, 1], 6, [4, 1, 1]),
        ([9, 6, 5, 1], 11, [9, 1, 1]),
    ],
)
def test_matches_lab_output(coins, amount, expected):
    assert greedy_coins(coins, amount) == expected


@pytest.mark.parametrize("amount", [68, 41, 99])
def test_greedy_is_best_for_the_lab_amounts(amount):
    coins = [25, 10, 5, 1]
    assert len(greedy_coins(coins, amount)) == fewest_coins(coins, amount)


@pytest.mark.parametrize("coins, amount", [([4, 3, 1], 6), ([9, 6, 5, 1], 11)])
def test_greedy_uses_one_coin_too_many(coins, amount):
    assert fewest_coins(coins, amount) == 2
    assert len(greedy_coins(coins, amount)) == 3


def test_coin_order_does_not_matter():
    assert greedy_coins([1, 25, 5, 10], 41) == [25, 10, 5, 1]


def test_zero_amount_needs_no_coins():
    assert greedy_coins([25, 10, 5, 1], 0) == []


def test_amount_that_cannot_be_made_is_left_short():
    assert sum(greedy_coins([5, 2], 6)) == 5


def test_zero_coin_is_rejected_instead_of_looping_forever():
    with pytest.raises(ValueError):
        greedy_coins([5, 0], 7)


def test_negative_amount_is_rejected():
    with pytest.raises(ValueError, match="negative"):
        greedy_coins([5, 1], -3)
