"""Draw the README images from the real search results. Run `python src/figures.py`."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle

from activity_selection import ACTIVITIES, RULES, select_activities
from grid_search import a_star, find, greedy
from maps import LAB_MAP

ASSETS = Path(__file__).resolve().parent.parent / "assets"

TEAL = "#0f766e"
VISITED = "#c7d2fe"
AMBER = "#f59e0b"
SLATE = "#64748b"
INK = "#1e293b"
LINE = "#e2e8f0"


def draw_search(ax, grid, visited, path, title) -> None:
    """Draw one map. The number in a cell is the order in which it was visited."""
    start = find(grid, "S")
    goal = find(grid, "E")

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            cell = (r, c)
            text = str(visited.index(cell) + 1) if cell in visited else ""
            if grid[r][c] == "#":
                face, ink = SLATE, "white"
            elif cell in (start, goal):
                face, ink = AMBER, INK
                text = grid[r][c]
            elif cell in path:
                face, ink = TEAL, "white"
            elif cell in visited:
                face, ink = VISITED, INK
            else:
                face, ink = "white", INK
            ax.add_patch(Rectangle((c, r), 1, 1, facecolor=face, edgecolor=LINE, linewidth=1.2))
            is_end = cell in (start, goal)
            ax.text(c + 0.5, r + 0.5, text, color=ink, ha="center", va="center",
                    fontsize=14 if is_end else 9, fontweight="bold" if is_end else "normal")

    ax.set_xlim(0, len(grid[0]))
    ax.set_ylim(len(grid), 0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"{title}\n{len(visited)} cells visited, path of {len(path) - 1} steps",
                 fontsize=13, color=INK, pad=10)


def grid_figure(folder: Path = ASSETS) -> Path:
    """Greedy and A* side by side on the lab map."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 6.3))
    for ax, search, title in (
        (axes[0], greedy, "Greedy Best-First Search"),
        (axes[1], a_star, "A* Search"),
    ):
        visited, path = search(LAB_MAP)
        draw_search(ax, LAB_MAP, visited, path, title)

    legend = [
        Patch(facecolor=AMBER, label="Start (S) and end (E)"),
        Patch(facecolor=TEAL, label="Final path"),
        Patch(facecolor=VISITED, label="Visited, not on path"),
        Patch(facecolor=SLATE, label="Wall"),
        Patch(facecolor="white", edgecolor=SLATE, label="Not visited"),
    ]
    fig.legend(handles=legend, loc="lower center", ncol=5, frameon=False, fontsize=10)
    fig.text(0.5, 0.075, "Numbers show the order in which cells were visited",
             ha="center", fontsize=10, color=SLATE)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.88, bottom=0.12, wspace=0.05)
    out = folder / "greedy_vs_astar.png"
    fig.savefig(out, dpi=150, facecolor="white")
    plt.close(fig)
    return out


def activity_figure(folder: Path = ASSETS) -> Path:
    """Timeline of all activities, with the chosen ones filled, for each rule."""
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.4), sharey=True)
    for ax, (rule, title) in zip(axes, RULES.items(), strict=True):
        chosen = select_activities(ACTIVITIES, rule)
        for row, activity in enumerate(ACTIVITIES):
            _, start, end = activity
            color = TEAL if activity in chosen else "#cbd5e1"
            ax.barh(row, end - start, left=start, height=0.62, color=color)
        ax.set_title(f"{title}: {len(chosen)} chosen", fontsize=12, color=INK)
        ax.set_yticks(range(len(ACTIVITIES)), [a[0] for a in ACTIVITIES])
        ax.set_xticks(range(0, 17, 2))
        ax.set_xlabel("Time", color=SLATE)
        ax.grid(axis="x", color=LINE, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, colors=INK)
        for side in ("top", "right", "left", "bottom"):
            ax.spines[side].set_visible(False)
    axes[0].invert_yaxis()
    fig.legend(handles=[Patch(facecolor=TEAL, label="Chosen"),
                        Patch(facecolor="#cbd5e1", label="Not chosen")],
               loc="lower center", ncol=2, frameon=False, fontsize=10)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    out = folder / "activity_selection.png"
    fig.savefig(out, dpi=150, facecolor="white")
    plt.close(fig)
    return out


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    print("Saved", grid_figure())
    print("Saved", activity_figure())
