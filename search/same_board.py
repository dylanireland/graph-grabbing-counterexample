#!/usr/bin/env python3
"""Checks that the counterexample which the two searches find is the board zero-one of boards.json.

    python3 same_board.py output1.txt output2.txt

For every line that begins with COUNTEREXAMPLE it builds the graph G that the line describes and looks for a
renaming of the vertices that turns it into the board, with the same edges and the same weights.
"""
import json
import re
import sys
from pathlib import Path


def neighbors(edges):
    near = {}
    for a, b in edges:
        near.setdefault(a, set()).add(b)
        near.setdefault(b, set()).add(a)
    return near


def renaming(near, weight, near2, weight2, name=None):
    """Extends name, a map from vertices of the first graph to vertices of the second, to all vertices, or returns None."""
    name = name or {}
    if len(name) == len(near):
        return name if len(near) == len(near2) else None
    v = next(x for x in near if x not in name)
    for u in near2:
        if u in name.values() or weight[v] != weight2[u] or len(near[v]) != len(near2[u]):
            continue
        if all((x in near[v]) == (y in near2[u]) for x, y in name.items()):
            whole = renaming(near, weight, near2, weight2, {**name, v: u})
            if whole:
                return whole
    return None


board = json.loads((Path(__file__).resolve().parent.parent / "boards.json").read_text())["zero-one"]
good = len(sys.argv) > 1
for file in sys.argv[1:]:
    lines = [line for line in Path(file).read_text().splitlines() if line.startswith("COUNTEREXAMPLE")]
    print("%s: %d counterexample%s" % (file, len(lines), "" if len(lines) == 1 else "s"))
    good = good and len(lines) == 1
    for line in lines:
        ones, leaves, edges = (re.search(part + r":([-\d ]*)", line).group(1).split() for part in ("Weight 1", "Leaf at", "Edges of H"))
        edges = [edge.split("-") for edge in edges] + [[v, "leaf " + v] for v in leaves]
        near = neighbors(edges)
        found = renaming(near, {v: int(v in ones) for v in near}, neighbors(board["edges"]), board["weights"])
        good = good and found is not None
        print("  the board zero-one with these names: " + ", ".join("%s = %s" % (v, u) for v, u in found.items() if "leaf" not in v)
              if found else "  this is not the board zero-one")
print("CONFIRMED" if good else "NOT CONFIRMED")
sys.exit(0 if good else 1)
