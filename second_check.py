#!/usr/bin/env python3
"""A second check of the boards in boards.json, written separately from verify.py. It shares no code with it.

    python3 second_check.py

It works with sets of names and exact fractions, and finds the winner by the plain definition of the
game: for every connected set R that can be left, best(R) is the most that the player to move collects.
"""
import json
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def solve(edges, w):
    nb = {v: set() for v in w}
    for a, b in edges:
        nb[a].add(b)
        nb[b].add(a)

    def is_connected(R):
        if not R:
            return True
        s = next(iter(R))
        seen, stack = {s}, [s]
        while stack:
            for u in nb[stack.pop()]:
                if u in R and u not in seen:
                    seen.add(u)
                    stack.append(u)
        return len(seen) == len(R)

    @lru_cache(None)
    def best(R):
        t = sum(w[v] for v in R)
        m = None
        for v in R:
            Q = R - {v}
            if is_connected(Q):
                x = t - (best(Q) if Q else 0)
                if m is None or x > m:
                    m = x
        return m

    full = frozenset(w)
    side = {next(iter(w)): 0}
    stack = list(side)
    bipartite = True
    while stack:
        v = stack.pop()
        for u in nb[v]:
            if u not in side:
                side[u] = 1 - side[v]
                stack.append(u)
            elif side[u] == side[v]:
                bipartite = False
    if not (bipartite and len(side) == len(w) and len(w) % 2 == 0 and min(w.values()) >= 0):
        return None
    openings = {v: sum(w.values()) - best(full - {v}) for v in w if is_connected(full - {v})}
    return best(full), sum(w.values()), openings


sys.setrecursionlimit(10000)
wrong = 0
for name, board in json.loads((Path(__file__).parent / "boards.json").read_text()).items():
    answer = solve(board["edges"], {v: Fraction(x) for v, x in board["weights"].items()})
    if answer is None:
        wrong += 1
        print(f"{name}: not a connected bipartite graph with an even number of vertices and no negative weight")
        continue
    first, total, openings = answer
    print(f"{name}: first player {first} of {total}, second player {total - first}")
    print("  first move and what the first player gets after it:", ", ".join(f"{v}: {x}" for v, x in openings.items()))
    if 2 * first >= total or first != board["first"] or total - first != board["second"]:
        wrong += 1
        print("  NOT CONFIRMED")
print("CONFIRMED" if not wrong else "NOT CONFIRMED")
sys.exit(1 if wrong else 0)
