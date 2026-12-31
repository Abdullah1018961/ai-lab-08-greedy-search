"""Task D: Greedy Best-First Search and A* on a grid map.

The frontier is a plain list and the best cell is found with a loop. When two
cells have the same score, the one that was added first is chosen. This order
decides the exact number of visited cells, so it must stay as it is.
"""

Cell = tuple[int, int]  # (row, column)


def find(grid: list[str], letter: str) -> Cell:
    """Return the position of a letter on the map."""
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == letter:
                return (r, c)
    raise ValueError(f"The map has no {letter!r} cell")


def distance(cell: Cell, goal: Cell) -> int:
    """Manhattan distance: the heuristic h(n). It ignores walls."""
    row_distance = abs(cell[0] - goal[0])
    col_distance = abs(cell[1] - goal[1])
    return row_distance + col_distance


def neighbors(grid: list[str], cell: Cell) -> list[Cell]:
    """Open cells next to this one, in the order up, down, left, right."""
    r, c = cell
    result = []
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        nr = r + dr
        nc = c + dc
        # Check map boundaries and walls
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            if grid[nr][nc] != "#":
                result.append((nr, nc))

    return result


def build_path(came_from: dict[Cell, Cell | None], goal: Cell) -> list[Cell]:
    """Walk back from the goal to the start. Empty list if the goal was not reached."""
    if goal not in came_from:
        return []

    path = []
    cell: Cell | None = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]

    path.reverse()
    return path


def greedy(grid: list[str]) -> tuple[list[Cell], list[Cell]]:
    """Greedy Best-First Search: always expand the cell with the smallest h(n)."""
    start = find(grid, "S")
    goal = find(grid, "E")

    frontier = [start]
    came_from: dict[Cell, Cell | None] = {start: None}
    visited = []

    while len(frontier) > 0:
        # Select the cell closest to the goal
        best = frontier[0]
        for cell in frontier:
            if distance(cell, goal) < distance(best, goal):
                best = cell

        frontier.remove(best)
        visited.append(best)

        if best == goal:
            break

        for nxt in neighbors(grid, best):
            if nxt not in came_from:
                came_from[nxt] = best
                frontier.append(nxt)

    return visited, build_path(came_from, goal)


def a_star(grid: list[str]) -> tuple[list[Cell], list[Cell]]:
    """A* search: always expand the cell with the smallest f(n) = g(n) + h(n)."""
    start = find(grid, "S")
    goal = find(grid, "E")

    frontier = [start]
    came_from: dict[Cell, Cell | None] = {start: None}
    cost = {start: 0}
    visited = []

    while len(frontier) > 0:
        # Select the cell with the smallest cost so far + distance left
        best = frontier[0]
        for cell in frontier:
            if cost[cell] + distance(cell, goal) < cost[best] + distance(best, goal):
                best = cell

        frontier.remove(best)
        visited.append(best)

        if best == goal:
            break

        for nxt in neighbors(grid, best):
            new_cost = cost[best] + 1

            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                came_from[nxt] = best
                if nxt not in frontier:
                    frontier.append(nxt)

    return visited, build_path(came_from, goal)


def show(grid: list[str], visited: list[Cell], path: list[Cell]) -> str:
    """Draw the map as text: * is the path, o is visited but not on the path."""
    lines = []
    for r in range(len(grid)):
        line = ""
        for c in range(len(grid[r])):
            ch = grid[r][c]
            if ch == ".":
                if (r, c) in path:
                    ch = "*"
                elif (r, c) in visited:
                    ch = "o"
            line = line + ch
        lines.append(line)
    return "\n".join(lines)
