# Lab 08: Greedy Algorithms and A* Search

Three greedy algorithms in Python, with examples of where a greedy choice gives the best answer and where it does not.

[![CI](https://github.com/Abdullah1018961/ai-lab-08-greedy-search/actions/workflows/ci.yml/badge.svg)](https://github.com/Abdullah1018961/ai-lab-08-greedy-search/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-4f46e5)
[![License: MIT](https://img.shields.io/badge/license-MIT-0f766e)](LICENSE)

![Greedy Best-First Search and A* on the lab map](assets/greedy_vs_astar.png)

On the same map, Greedy Best-First Search looks at fewer cells but takes a longer route. A* looks at more cells and finds the shortest route.

## Results

These numbers are printed in my [lab notebook](notebooks/lab08_greedy_search.ipynb), and the code in `src/` gives the same values.

**Search on 10x10 maps**

| Map | Greedy visited | Greedy path | A* visited | A* path |
|---|---:|---:|---:|---:|
| Lab map | 31 | 23 steps | 57 | **15 steps** |
| Open map (no walls) | 8 | 7 steps | 8 | 7 steps |
| My own map (5 walls) | 10 | 9 steps | 19 | 9 steps |

**Coin change**

| Coins | Amount | Greedy answer | Best answer | Greedy is best? |
|---|---:|---|---|---|
| 25, 10, 5, 1 | 68 | 7 coins | 7 coins | Yes |
| 25, 10, 5, 1 | 41 | 4 coins | 4 coins | Yes |
| 4, 3, 1 | 6 | 4+1+1 (3 coins) | 3+3 (2 coins) | No |
| 9, 6, 5, 1 | 11 | 9+1+1 (3 coins) | 6+5 (2 coins) | No |

**Activity selection (11 activities)**

| Rule | Chosen | Count |
|---|---|---:|
| Earliest end time | A, D, H, K | 4 |
| Earliest start time | C, G, K | 3 |
| Shortest duration | B, D, H, K | 4 |

![Activities chosen by each rule](assets/activity_selection.png)

## How it works

**Coin change.** Take the biggest coin that still fits and repeat. The choice is never undone, so an early 4 can block the better 3+3.

**Activity selection.** Sort the activities by one rule, then keep each activity that does not clash with one already chosen.

**Grid search.** Both searches keep a list of cells to explore, called the frontier. They differ only in how they pick the next cell:

| Search | Picks the cell with the smallest | Meaning |
|---|---|---|
| Greedy Best-First | $h(n)$ | estimated distance left |
| A* | $f(n) = g(n) + h(n)$ | steps so far + estimated distance left |

The estimate is the Manhattan distance:

```math
h(n) = |r_n - r_{goal}| + |c_n - c_{goal}|
```

It never overestimates when moves are only up, down, left and right, so A* finds a shortest path. If two cells have the same score, the one added first is used.

## Quick start

```bash
git clone https://github.com/Abdullah1018961/ai-lab-08-greedy-search.git
cd ai-lab-08-greedy-search
pip install -r requirements.txt

python src/main.py                                # every task
python src/main.py coins --coins 4 3 1 --amount 6 # your own coins
python src/main.py activities                     # three selection rules
python src/main.py grid --map own                 # lab, open or own
python src/figures.py                             # draw the images again
```

Only the images need matplotlib. The algorithms use plain Python.

## Project structure

```text
src/
  coin_change.py         Tasks A and B
  activity_selection.py  Task C
  grid_search.py         Task D: Greedy Best-First Search and A*
  maps.py                the three maps
  main.py                command line
  figures.py             draws the images in assets/
tests/                   automated checks
notebooks/               original lab notebook, with outputs
report/                  submitted lab report (PDF); its lab-map
                         screenshot is missing, see the image above
```

## Tests

```bash
pip install pytest ruff
pytest -q
ruff check .
```

The tests check the exact numbers from the notebook. They also compare both searches with breadth-first search on 200 random maps, and check the best coin and activity answers by brute force.

## What I learned and limitations

- Greedy algorithms make quick local choices, but those choices do not always give the best overall result.
- Greedy is useful when a quick result is acceptable. A* is better when the shortest path matters.
- Manhattan distance ignores walls, so a cell can look close to the goal while a wall blocks the way.
- Coin change does not look for another combination when greedy gets stuck. With coins 5 and 2 and amount 6, it takes 5 and reports 1 left over.
- The frontier is a plain list that is scanned each time. This is easy to follow and fine for a 10x10 map, but slow for large ones.

**Changes from the notebook.** The activity check now compares with every chosen activity, not only the last one. Before, the shortest-duration rule could reject an earlier activity that would fit. The lab results stay the same. Coins of zero or less are now rejected, because a zero coin caused an endless loop. Negative amounts are rejected too.

---

**Abdullah Haider** · 2025(S)-CYS-69 · Section B<br>
CYS-241L Artificial Intelligence · Instructor: Hafiz Muhammad Mubashar Imran<br>
Department of Cyber Security, University of Engineering and Technology (UET), Lahore<br>
[All labs](https://github.com/Abdullah1018961/AI_ML_LAB_CYS_69)
