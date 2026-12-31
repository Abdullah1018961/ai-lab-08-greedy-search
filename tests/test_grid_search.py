import random
from collections import deque

import pytest

from figures import activity_figure, grid_figure
from grid_search import a_star, distance, find, greedy, neighbors, show
from maps import LAB_MAP, MAPS


def shortest_steps(grid):
    """Breadth-first search, used only as an independent check. None = no path."""
    start, goal = find(grid, "S"), find(grid, "E")
    steps = {start: 0}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        if cell == goal:
            return steps[cell]
        for nxt in neighbors(grid, cell):
            if nxt not in steps:
                steps[nxt] = steps[cell] + 1
                queue.append(nxt)
    return None


# Values printed in the lab notebook and in the report table
@pytest.mark.parametrize(
    "name, search, visited_count, steps",
    [
        ("lab", greedy, 31, 23),
        ("lab", a_star, 57, 15),
        ("open", greedy, 8, 7),
        ("open", a_star, 8, 7),
        ("own", greedy, 10, 9),
        ("own", a_star, 19, 9),
    ],
)
def test_matches_lab_output(name, search, visited_count, steps):
    visited, path = search(MAPS[name])
    assert len(visited) == visited_count
    assert len(path) - 1 == steps


def test_greedy_map_drawing_matches_notebook():
    assert show(LAB_MAP, *greedy(LAB_MAP)).splitlines() == [
        "..........",
        "...#......",
        "..o#......",
        ".oo#####..",
        "oS*#***#E*",
        ".o*#*o*#.*",
        "..***o*##*",
        "..####*##*",
        "......*##*",
        "......****",
    ]


def test_helpers_match_notebook():
    start, goal = find(LAB_MAP, "S"), find(LAB_MAP, "E")
    assert (start, goal) == ((4, 1), (4, 8))
    assert distance(start, goal) == 7
    assert neighbors(LAB_MAP, start) == [(3, 1), (5, 1), (4, 0), (4, 2)]


def test_neighbors_respect_corners_and_walls():
    assert neighbors(["S#", ".E"], (0, 0)) == [(1, 0)]


@pytest.mark.parametrize("search", [greedy, a_star])
@pytest.mark.parametrize("name", list(MAPS))
def test_path_is_connected_and_avoids_walls(name, search):
    grid = MAPS[name]
    _, path = search(grid)
    assert path[0] == find(grid, "S")
    assert path[-1] == find(grid, "E")
    for cell, nxt in zip(path, path[1:], strict=False):
        assert nxt in neighbors(grid, cell)


def test_both_searches_against_bfs_on_random_maps():
    """A* must always equal the shortest path. Greedy may be longer, never shorter."""
    rng = random.Random(69)
    for _ in range(200):
        cells = [["#" if rng.random() < 0.3 else "." for _ in range(8)] for _ in range(8)]
        cells[0][0], cells[7][7] = "S", "E"
        grid = ["".join(row) for row in cells]
        best = shortest_steps(grid)
        _, greedy_path = greedy(grid)
        _, a_star_path = a_star(grid)
        if best is None:
            assert greedy_path == a_star_path == []
        else:
            assert len(a_star_path) - 1 == best
            assert len(greedy_path) - 1 >= best


def test_closed_goal_gives_empty_path():
    grid = ["S.#E", "..##"]
    for search in (greedy, a_star):
        visited, path = search(grid)
        assert path == []
        assert len(visited) == 4


def test_map_without_goal_is_rejected():
    with pytest.raises(ValueError):
        greedy(["S..."])


def test_figures_are_created(tmp_path):
    assert grid_figure(tmp_path).stat().st_size > 0
    assert activity_figure(tmp_path).stat().st_size > 0
