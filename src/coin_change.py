"""Tasks A and B: greedy coin change, where greedy works and where it fails."""


def greedy_coins(coins: list[int], amount: int) -> list[int]:
    """Take the biggest coin that still fits, again and again.

    If the coins cannot make the amount exactly, the part that can be made is
    returned, so ``sum(result)`` can be smaller than ``amount``.
    """
    if any(coin <= 0 for coin in coins):
        raise ValueError("Coins must be positive numbers")
    if amount < 0:
        raise ValueError("The amount must not be negative")

    result = []

    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            result.append(coin)
            amount = amount - coin

    return result
