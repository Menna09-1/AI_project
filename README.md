# Water Jug Problem Solver

A Python program that solves the classic **Water Jug puzzle** using four search algorithms: **BFS, DFS, IDS and UCS**.
It was built for the *Introduction to Artificial Intelligence* course (Lecture 2: Uninformed Search).

## The problem

We have two jugs with no markings and a water tap. The user enters the capacity of jug 1, the capacity of jug 2 and a target amount.
The program finds a sequence of actions that leaves exactly the target amount in one of the jugs.

Example: jugs of 4 L and 3 L, target 2 L.

```
Start -> (0, 0)
Fill jug 2 -> (0, 3)
Pour jug 2 into jug 1 -> (3, 0)
Fill jug 2 -> (3, 3)
Pour jug 2 into jug 1 -> (4, 2)
Steps: 4 | Cost: 10 | Expanded: 10
```

## How we modeled it as a search problem

| Part | In our program |
|---|---|
| State | `(a, b)`: liters in jug 1 and liters in jug 2 |
| Initial state | `(0, 0)` |
| Actions | Fill jug 1, Fill jug 2, Empty jug 1, Empty jug 2, Pour jug 1 into jug 2, Pour jug 2 into jug 1 |
| Goal test | Any jug contains the target amount |
| Path cost | Total liters of water used (see below) |

**Cost of one action** (needed for UCS):
- Fill: the amount of water added.
- Empty: the amount of water thrown away.
- Pour: the amount of water moved.

**No-solution check:** a solution exists only if the target is not bigger than both jugs and the target is divisible by `gcd(cap1, cap2)`.
For example, jugs 4 and 6 with target 5 has no solution.

## Files

| File | What it does |
|---|---|
| `core.py` | States, the six actions (`successors`), goal test, solvability check, path cost |
| `bfs_dfs.py` | Breadth-First Search (queue) and Depth-First Search (stack) |
| `ids_search.py` | Depth-limited search and Iterative Deepening Search |
| `ucs_search.py` | Uniform-Cost Search (always expands the cheapest path) |
| `compare.py` | Runs all four algorithms and prints a comparison table |
| `main.py` | Console program (input, menu, solution steps, comparison) |
| `gui.py` | Simple graphical interface (tkinter) that shows the jugs and the water step by step |

Every algorithm takes `(cap1, cap2, target)` and returns `(path, expanded)`.
`path` is a list of `(state, action, cost)` steps, or `None` if there is no solution.

## How to run

You need Python 3 (no extra libraries; `tkinter` comes with Python).

```
python main.py     # console version
python gui.py      # graphical version
```

In the console version, enter the two jug sizes and the target, then choose an algorithm (1-4),
`5` to compare all algorithms on your problem, or `6` to compare on five ready examples.

In the GUI, type the three numbers, press an algorithm button, then press **Next step** to watch the water move.

## Results

Steps / total cost / expanded nodes for each algorithm:

| Problem (jug 1, jug 2, target) | BFS | DFS | IDS | UCS |
|---|---|---|---|---|
| 4, 3, 2 | 4 / 10 / 10 | 6 / 18 / 7 | 4 / 10 / 31 | 4 / 10 / 9 |
| 5, 3, 4 | 6 / 19 / 13 | 10 / 33 / 11 | 6 / 19 / 58 | 6 / 19 / 14 |
| 7, 5, 3 | 4 / 17 / 10 | 6 / 31 / 7 | 4 / 17 / 31 | 4 / 17 / 9 |
| 8, 5, 4 | 10 / 44 / 22 | 12 / 60 / 13 | 10 / 44 / 166 | 10 / 44 / 20 |
| 13, 8, 7 | 12 / 95 / 25 | 28 / 215 / 29 | 12 / 95 / 223 | 12 / 95 / 26 |
| 2, 7, 1 | 6 / 17 / 14 | 8 / 21 / 9 | 6 / 17 / 64 | 8 / 15 / 15 |

Running time depends on the computer, so run option `6` in `main.py` to see the times on your machine.

What we observed:
- **BFS** always finds the solution with the fewest steps.
- **DFS** is fast but can return a longer solution (for 13, 8, 7 it needs 28 steps instead of 12).
- **IDS** finds the same number of steps as BFS but expands many more nodes because it repeats the search at every depth limit.
- **UCS** always finds the cheapest solution. For `2, 7, 1` it uses more steps than BFS (8 instead of 6) but less water (15 instead of 17).

## Team

| Member | Part |
|---|---|
| شروق أحمد رمضان (240100513) | `core.py` |
| شهد محمد الصغير علي (240100698) | `bfs_dfs.py`, `main.py` |
| شهد أشرف محمد عبداللطيف (240100570) | `ids_search.py` |
| مروة عبدالله عبدالصمد (240100459) | `ucs_search.py`, `compare.py` |
| منة الله أحمد إبراهيم عبدالعزيز (240100445) | `gui.py` |
