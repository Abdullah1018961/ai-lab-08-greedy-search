"""Lab 08 command line. Run `python src/main.py` to see every task."""

import argparse

from activity_selection import ACTIVITIES, RULES, select_activities
from coin_change import greedy_coins
from grid_search import a_star, greedy, show
from maps import MAPS

# (coins, amount, best answer worked out by hand in the lab report)
COIN_TESTS = [
    ([25, 10, 5, 1], 68, [25, 25, 10, 5, 1, 1, 1]),
    ([25, 10, 5, 1], 41, [25, 10, 5, 1]),
    ([4, 3, 1], 6, [3, 3]),
    ([9, 6, 5, 1], 11, [6, 5]),
]


def count(items: list[int]) -> str:
    """'1 coin' or '3 coins'."""
    return f"{len(items)} coin" + ("" if len(items) == 1 else "s")


def run_coins(coins: list[int] | None = None, amount: int | None = None) -> None:
    """Print greedy coin change for the lab tests, or for one custom test."""
    print("=== Greedy coin change ===")
    if coins is not None and amount is not None:
        answer = greedy_coins(coins, amount)
        print(f"Coins {coins}, amount {amount}: {answer} ({count(answer)})")
        if sum(answer) != amount:
            print(f"Greedy could not make the exact amount. Left over: {amount - sum(answer)}")
        return
    for coins, amount, best in COIN_TESTS:
        answer = greedy_coins(coins, amount)
        verdict = "greedy is best" if len(answer) == len(best) else "greedy fails"
        print(f"Coins {coins}, amount {amount}")
        print(f"  Greedy: {answer} ({count(answer)})")
        print(f"  Best by hand: {best} ({count(best)}) -> {verdict}")


def run_activities() -> None:
    """Print the activities chosen by each of the three rules."""
    print("=== Activity selection ===")
    for rule, title in RULES.items():
        chosen = select_activities(ACTIVITIES, rule)
        names = ", ".join(activity[0] for activity in chosen)
        print(f"{title}: {names} ({len(chosen)} activities)")


def run_grid(map_name: str) -> None:
    """Print both searches on one map."""
    grid = MAPS[map_name]
    print(f"=== Map: {map_name} ===")
    for title, search in (("Greedy Best-First Search", greedy), ("A* Search", a_star)):
        visited, path = search(grid)
        print(title)
        print(show(grid, visited, path))
        print("Visited cells:", len(visited))
        print("Path length:", len(path) - 1 if path else "no path found")
        print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 08: greedy algorithms")
    commands = parser.add_subparsers(dest="task")

    coins = commands.add_parser("coins", help="greedy coin change")
    coins.add_argument("--coins", type=int, nargs="+", help="coin values, e.g. 4 3 1")
    coins.add_argument("--amount", type=int, help="amount to make, e.g. 6")

    commands.add_parser("activities", help="activity selection with three rules")

    grid = commands.add_parser("grid", help="Greedy Best-First Search and A*")
    grid.add_argument("--map", choices=list(MAPS), default="lab")

    args = parser.parse_args()

    if args.task == "coins":
        if (args.coins is None) != (args.amount is None):
            parser.error("use --coins and --amount together")
        try:
            run_coins(args.coins, args.amount)
        except ValueError as error:
            parser.error(str(error))
    elif args.task == "activities":
        run_activities()
    elif args.task == "grid":
        run_grid(args.map)
    else:
        run_coins()
        print()
        run_activities()
        print()
        for map_name in MAPS:
            run_grid(map_name)


if __name__ == "__main__":
    main()
