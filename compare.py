import time
from core import total_cost
from bfs_dfs import bfs, dfs
from ids_search import ids
from ucs_search import ucs

all_algorithms = [("BFS", bfs), ("DFS", dfs), ("IDS", ids), ("UCS", ucs)]


def compare(cap1, cap2, target):
    print("Jugs", cap1, "and", cap2, "- target", target)
    print("Algorithm | Steps | Cost | Expanded | Time (ms)")

    for name, algorithm in all_algorithms:
        start = time.time()
        path, expanded = algorithm(cap1, cap2, target)
        end = time.time()
        ms = round((end - start) * 1000, 3)

        if path is None:
            print(name, "| no solution")
        else:
            print(name, "|", len(path) - 1, "|", total_cost(path), "|", expanded, "|", ms)

    print()
