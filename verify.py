#!/usr/bin/env python3
"""Checks the counterexamples to the graph grabbing conjecture of D. E. Seacrest and T. Seacrest.

    python3 verify.py                checks every board in boards.json
    python3 verify.py --positive     also checks the same boards with 1 added to every weight
    python3 verify.py --family 6     also checks the boards built from K(m,m) for m = 4 to 6, and shows
                                     that m = 3 is too small
    python3 verify.py --play cube    lets you play the first player against best play

The game: a connected graph has a weight of at least 0 on every vertex. Two players take turns. A move
removes a vertex and collects its weight, and the vertices that are left must be connected. The game
ends when no vertex is left. The conjecture: if the graph is bipartite and has an even number of
vertices, the first player can always collect at least half of the total weight.

The program knows only these rules. For every set of vertices that can be left at some moment it works
out how much the player to move can still collect with best play. If the player to move takes v from the
set S, the other player gets best(S without v) of what is left, so the player to move gets the weight of
S minus that number. best(S) is the largest value of this over all moves that are allowed.
"""
import argparse
import json
import os
import sys


def need(condition, complaint):
    if not condition:
        sys.exit("NOT CONFIRMED: " + complaint)


def prepare(board):
    """Names, neighbors as bit sets, weights. Stops if the board is not one the conjecture is about."""
    names = list(board["weights"])
    number = {name: i for i, name in enumerate(names)}
    near = [0] * len(names)
    for a, b in board["edges"]:
        need(a != b and not near[number[a]] >> number[b] & 1, "loop or double edge")
        near[number[a]] |= 1 << number[b]
        near[number[b]] |= 1 << number[a]
    weight = [board["weights"][name] for name in names]
    need(len(names) % 2 == 0, "odd number of vertices")
    need(min(weight) >= 0, "negative weight")
    need(connected((1 << len(names)) - 1, near), "not connected")
    color = {0: 0}                                 # two colors, neighbors always different
    todo = [0]
    while todo:
        v = todo.pop()
        for u in range(len(names)):
            if near[v] >> u & 1:
                if u not in color:
                    color[u] = 1 - color[v]
                    todo.append(u)
                need(color[u] != color[v], "not bipartite")
    return names, near, weight


def connected(rest, near):
    """Is the set of vertices empty or connected?"""
    reached = grow = rest & -rest
    while grow:
        v = (grow & -grow).bit_length() - 1
        grow &= grow - 1
        new = near[v] & rest & ~reached
        reached |= new
        grow |= new
    return reached == rest


def solver(near, weight):
    known = {0: 0}
    legal = {0: True}

    def moves(rest):
        for v in range(len(weight)):
            if rest >> v & 1:
                left = rest & ~(1 << v)
                if left not in legal:
                    legal[left] = connected(left, near)
                if legal[left]:
                    yield v, left

    def best(rest):
        if rest not in known:
            total = sum(w for v, w in enumerate(weight) if rest >> v & 1)
            known[rest] = max(total - best(left) for v, left in moves(rest))
        return known[rest]

    return best, moves, known


def family(m):
    """K(m,m) without a perfect matching, and a leaf on every vertex. m = 4 is the cube. See proof.md."""
    weights = {}
    for i in range(1, m + 1):
        weights["x%d" % i], weights["x%d leaf" % i] = 2, 1
        weights["y%d" % i], weights["y%d leaf" % i] = 2 if i == 1 else 1, 0
    edges = [["x%d" % i, "y%d" % j] for i in range(1, m + 1) for j in range(1, m + 1) if i != j]
    edges += [[c, c + " leaf"] for c in list(weights) if not c.endswith("leaf")]
    return {"weights": weights, "edges": edges, "first": 2 * m, "second": 2 * m + 1}


def positive(board):
    """The same board with 1 added to every weight. Each player takes half of the vertices."""
    half = len(board["weights"]) // 2
    return {"weights": {name: weight + 1 for name, weight in board["weights"].items()}, "edges": board["edges"],
            "first": board["first"] + half, "second": board["second"] + half}


def check(title, board, counterexample=True):
    names, near, weight = prepare(board)
    best, moves, known = solver(near, weight)
    full = (1 << len(names)) - 1
    first, total = best(full), sum(weight)
    print("%s: %d vertices, %d edges, total weight %d" % (title, len(names), len(board["edges"]), total))
    print("  first player %d, second player %d (%d sets of vertices examined)" % (first, total - first, len(known) - 1))
    good = first == board["first"] and total - first == board["second"] and (2 * first < total) == counterexample
    if not good:
        print("  THIS IS NOT THE EXPECTED RESULT")
    elif counterexample:
        print("  the first player cannot get half")
    else:
        print("  the first player gets more than half, as expected: this is not a counterexample")
    return good


def play(board):
    names, near, weight = prepare(board)
    best, moves, known = solver(near, weight)
    rest, got = (1 << len(names)) - 1, [0, 0]
    print("You move first. You can collect at most %d of %d." % (best(rest), sum(weight)))
    while rest:
        now = {names[v]: v for v, left in moves(rest)}
        print("\nleft:", ", ".join("%s (%d)" % (names[v], weight[v]) for v in range(len(names)) if rest >> v & 1))
        name = None
        while name not in now:
            try:
                name = input("take one of %s: " % ", ".join(now)).strip()
            except EOFError:
                return print()
        rest &= ~(1 << now[name])
        got[0] += weight[now[name]]
        if rest:
            v, left = min(moves(rest), key=lambda move: best(move[1]))
            rest = left
            got[1] += weight[v]
            print("the second player takes %s (%d)" % (names[v], weight[v]))
        print("you %d, second player %d" % tuple(got))
    print("Half of the total is %g." % (sum(weight) / 2))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "boards.json")) as file:
        boards = json.load(file)
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--positive", action="store_true", help="also check the boards with 1 added to every weight")
    parser.add_argument("--family", type=int, metavar="M", default=0, help="also check the family for m = 4 to M")
    parser.add_argument("--play", choices=list(boards), help="play the first player on one of the boards")
    args = parser.parse_args()
    if args.play:
        return play(boards[args.play])
    good = [check(title, board) for title, board in boards.items()]
    if args.positive:
        good += [check(title + ", 1 added to every weight", positive(board)) for title, board in boards.items()]
    good += [check("family, m = %d" % m, family(m)) for m in range(4, args.family + 1)]
    if args.family:
        good.append(check("family, m = 3", dict(family(3), first=7, second=6), counterexample=False))
    if not all(good):
        sys.exit("NOT CONFIRMED")
    print("CONFIRMED: every board above is a counterexample%s." % (", except the family for m = 3" if args.family else ""))


if __name__ == "__main__":
    main()
