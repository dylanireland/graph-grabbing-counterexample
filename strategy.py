#!/usr/bin/env python3
"""Plays the strategy of the proof for the family against every possible play of the first player.

    python3 strategy.py          m = 4 to 7
    python3 strategy.py 8        m = 4 to 8

Every lemma and every claim of the proof is one function below, with the same cases. The function gets a position,
goes through all legal moves of Alice, the first player, answers each of them as the proof says, and checks that Bob,
the second player, has at least as many points as the proof promises. The program stops with an error
  - if the proof has no answer to a legal move of Alice,
  - if an answer of Bob is not a legal move,
  - if a position does not fulfil the conditions of the lemma or claim that is applied to it,
  - if Bob gets fewer points than promised.
It never searches for a good move of Bob. The rules of the game are in moves().

The lemmas and claims have the names of the author's paper on this counterexample. The strategy is also written out in
proof.md, where Lemma 2 is called Lemma 1, Claim 1 is N', Claim 2 is K and N, Claim 3 is M, Lemma 3 is Lemma 2,
Claim 4 is P and Q, and Lemma 4 is Lemma 3.

The core vertices are x1, ..., xm and y1, ..., ym. A position is a pair: the set of the core vertices that are left, and
the set of those that still have their leaf. A core vertex v is leafy if it has its leaf and bare if not, to bare v is
to remove its leaf, to take v is to remove v itself, and v is free if it is bare and can be taken.
"""
import sys
from functools import lru_cache


# ---- the rules

def adjacent(u, v):
    return u[0] != v[0] and u[1:] != v[1:]


@lru_cache(None)
def connected(core):
    reached, todo = set(), list(core)[:1]
    while todo:
        v = todo.pop()
        if v not in reached:
            reached.add(v)
            todo += [u for u in core if adjacent(u, v)]
    return len(reached) == len(core)


@lru_cache(None)
def moves(position):
    """All legal moves while the core has at least two vertices."""
    core, leafy = position
    need(len(core) >= 2, "a position with fewer than two core vertices")
    return [("bares", v) for v in sorted(leafy)] + \
           [("takes", v) for v in sorted(core - leafy) if connected(core - {v})]


def play(position, move):
    need(move in moves(position), "%s is not a legal move" % (move,))
    core, leafy = position
    kind, v = move
    return (core, leafy - {v}) if kind == "bares" else (core - {v}, leafy)


# ---- points: Bob gets one when he takes an x or y1, and when Alice bares a y

def bob(position, kind, v):
    """Bob's answer: the new position and the point that he gets for it, 1 or 0."""
    return play(position, (kind, v)), int(kind == "takes" and heavy(v))


def alice(position):
    """Every legal move of Alice, the new position, and the point that Bob gets for it."""
    return [(kind, v, play(position, (kind, v)), int(kind == "bares" and v[0] == "y")) for kind, v in moves(position)]


def heavy(v):
    return v[0] == "x" or v == "y1"


# ---- helpers

def need(condition, complaint):
    if not condition:
        sys.exit("THE PROOF FAILS: " + complaint)


def no_answer(where, position, kind, v):
    need(False, "%s has no answer when Alice %s %s in %s" % (where, kind, v, show(position)))


def show(position):
    return " ".join(v + ("+leaf" if v in position[1] else "") for v in sorted(position[0]))


def worth(points, promised, where, position):
    """The end of a proof: in every case Bob has the promised number of points. Only this number is used later."""
    need(min(points) >= promised, "%s promises %d and gives %d in %s" % (where, promised, min(points), show(position)))
    return promised


def side(position, letter):
    return sorted(v for v in position[0] if v[0] == letter)


def full(position):
    return position[0] == position[1]


# ---- Lemma 2: the core is a star with center c

def star(position):
    core, leafy = position
    for c in sorted(core, key=lambda v: v[0] == "x"):          # with two core vertices either one is a center
        others = core - {c}
        if all(adjacent(c, v) for v in others) and len({v[0] for v in others}) == 1:
            yield c, others


@lru_cache(None)
def lemma2a(position, c):                                      # Bob to move
    core, leafy = position
    others = core - {c}
    need(heavy(c) and c not in leafy and others == leafy and (c, others) in star(position), "conditions of Lemma 2(a)")
    if len(others) == 1:
        position, point = bob(position, "takes", c)
        return worth([point], 1, "Lemma 2(a)", position)
    v = min(others)
    position, point = bob(position, "bares", v)
    return worth([point + star_with_bare_center(position, c, v)], 1, "Lemma 2(a)", position)


def star_with_bare_center(position, c, v):                     # after Bob has bared v, Alice to move
    points = []
    for kind, a, after, point in alice(position):
        if (kind, a) == ("takes", v):
            points.append(point + lemma2a(after, c))
        elif kind == "bares" and c[0] == "x":
            points.append(point)                               # she has bared a y
        elif kind == "bares" and c == "y1":
            after, more = bob(after, "takes", v)
            points.append(point + more)
        else:
            no_answer("Lemma 2(a)", position, kind, a)
    return min(points)


@lru_cache(None)
def lemma2b(position, c):                                      # Alice to move
    core, leafy = position
    others = core - {c}
    need(c[0] == "x" and c not in leafy and len(others - leafy) == 1 and others & leafy and (c, others) in star(position),
         "conditions of Lemma 2(b)")
    v, = others - leafy
    return worth([star_with_bare_center(position, c, v)], 1, "Lemma 2(b)", position)


@lru_cache(None)
def lemma2c(position):                                         # Alice to move
    need(full(position), "conditions of Lemma 2(c)")
    c, others = next(star(position), (None, None))
    need(c, "Lemma 2(c) needs a star")
    points = []
    for kind, a, after, point in alice(position):
        if a[0] == "y":
            points.append(point)
        elif a != c:
            after, more = bob(after, "takes", a)
            points.append(point + more)
        else:
            points.append(point + lemma2a(after, c))
    return worth(points, 1, "Lemma 2(c)", position)


@lru_cache(None)
def lemma2d(position):                                         # Alice to move
    need(full(position) and side(position, "y") == ["y1"] and len(position[0]) >= 3, "conditions of Lemma 2(d)")
    points = []
    for kind, a, after, point in alice(position):
        if a[0] == "x":
            after, more = bob(after, "takes", a)
            points.append(point + more + lemma2c(after))
        else:
            points.append(point + lemma2a(after, "y1"))
    return worth(points, 2, "Lemma 2(d)", position)


# ---- Lemma 3: two x's are left

def two_x(position):
    """x_p, x_q, alpha, beta (None if gone) and the common y's."""
    xs, ys = side(position, "x"), side(position, "y")
    need(len(xs) == 2, "two x's")
    p, q = xs
    alpha, beta = "y" + q[1:], "y" + p[1:]
    return p, q, alpha if alpha in ys else None, beta if beta in ys else None, [y for y in ys if y not in (alpha, beta)]


@lru_cache(None)
def claim1(position):                                          # Alice to move
    p, q, alpha, beta, common = two_x(position)
    if alpha is None:                                          # the same with the two x's exchanged
        p, q, alpha, beta = q, p, beta, alpha
    leafy, k = position[1], len(common)
    need(alpha and not beta and k >= 1 and leafy == {q, *common}, "conditions of Claim 1")
    points = []
    for kind, a, after, point in alice(position):
        if (kind, a) == ("takes", alpha):
            after, more = bob(after, "takes", p)
            points.append(point + more + lemma2c(after))
        elif (kind, a) == ("bares", q):
            after, more = bob(after, "takes", q)
            points.append(point + more + lemma2b(after, p))
        elif kind == "bares" and a in common:
            if k == 1:
                points.append(point)
            else:
                after, more = bob(after, "takes", a)
                points.append(point + more + claim1(after))
        else:
            no_answer("Claim 1", position, kind, a)
    return worth(points, min(k, 2), "Claim 1", position)


@lru_cache(None)
def claim2(position):                                          # Alice to move
    p, q, alpha, beta, common = two_x(position)
    if beta:                                                   # by symmetry let beta be gone
        p, q, alpha, beta = q, p, beta, alpha
    k = len(common)
    need(full(position) and not beta and k >= 1, "conditions of Claim 2")
    points = []
    for kind, a, after, point in alice(position):
        if a == q or (a == p and not alpha):
            after, more = bob(after, "takes", a)
            points.append(point + more + lemma2c(after))
        elif a == p:
            after, more = bob(after, "bares", alpha)
            points.append(point + more + claim1(after))
        elif a == alpha:
            after, more = bob(after, "takes", alpha)
            points.append(point + more + claim2(after))
        elif k == 1:
            points.append(point)
        else:
            after, more = bob(after, "takes", a)
            points.append(point + more + claim2(after))
    return worth(points, min(k, 2), "Claim 2", position)


@lru_cache(None)
def claim3(position):                                          # Alice to move
    p, q, alpha, beta, common = two_x(position)
    leafy, k = position[1], len(common)
    need(alpha and beta and k >= 1 and leafy >= set(common) and (alpha in leafy) == (beta in leafy)
         and (p in leafy) == (q in leafy), "conditions of Claim 3")
    outer_leafy, x_leafy = alpha in leafy, p in leafy
    other = {p: q, q: p, alpha: beta, beta: alpha}
    points = []
    for kind, a, after, point in alice(position):
        if kind == "bares" and a in other:                     # she bares an x, or alpha or beta
            after, more = bob(after, "bares", other[a])
            points.append(point + more + claim3(after))
        elif kind == "takes" and a in (alpha, beta):
            free, rest = (p, q) if a == alpha else (q, p)
            if not x_leafy:
                after, more = bob(after, "takes", free)
                points.append(point + more + lemma2b(after, rest))
            else:
                after, more = bob(after, "takes", other[a])
                points.append(point + more + claim2(after))
        elif kind == "bares" and a in common:
            if k >= 2:
                after, more = bob(after, "takes", a)
                points.append(point + more + claim3(after))
            elif not outer_leafy:
                points.append(point)
            else:
                points.append(point + claim3_last_part(after, p, q, alpha, beta))
        else:
            no_answer("Claim 3", position, kind, a)
    return worth(points, min(k, 2) + outer_leafy, "Claim 3", position)


def claim3_last_part(position, p, q, alpha, beta):
    """k = 1, the common y is bare, alpha and beta are leafy, Bob to move and in need of one more point."""
    points = []
    if p in position[1]:
        position, point = bob(position, "bares", p)
        for kind, a, after, more in alice(position):
            if kind == "bares" and a in (alpha, beta):
                points.append(point + more)
            elif (kind, a) == ("bares", q):
                points.append(point + more + claim3_last_part(after, p, q, alpha, beta))
            else:
                no_answer("Claim 3, last part", position, kind, a)
        return min(points)
    position, point = bob(position, "bares", alpha)
    for kind, a, after, more in alice(position):
        if (kind, a) == ("bares", beta):
            points.append(point + more)
        elif (kind, a) == ("takes", alpha):
            after, last = bob(after, "takes", p)
            points.append(point + more + last)
        else:
            no_answer("Claim 3, last part", position, kind, a)
    return min(points)


def lemma3(position):                                          # Alice to move
    p, q, alpha, beta, common = two_x(position)
    b = len(side(position, "y"))
    need(full(position) and b >= 3, "conditions of Lemma 3")
    both = bool(alpha and beta)
    return worth([claim3(position) if both else claim2(position)], 3 if both and b >= 4 else 2, "Lemma 3", position)


# ---- Lemma 4: two y's are left

def two_y(position):
    """y_r, y_s, rho, sigma (None if gone) and the common x's. If y1 is there, it is y_r."""
    xs, ys = side(position, "x"), side(position, "y")
    need(len(ys) == 2, "two y's")
    r, s = ys
    rho, sigma = "x" + s[1:], "x" + r[1:]
    return r, s, rho if rho in xs else None, sigma if sigma in xs else None, [x for x in xs if x not in (rho, sigma)]


@lru_cache(None)
def claim4(position):                                          # Bob to move
    r, s, rho, sigma, common = two_y(position)
    core, leafy = position
    need(len(common) == 1 and leafy == core - set(common), "conditions of Claim 4")
    z, = common
    promised = 2 if rho and r == "y1" else 1
    points = []
    if not sigma:
        position, point = bob(position, "bares", s)
        for kind, a, after, more in alice(position):
            if (kind, a) == ("takes", s):
                after, last = bob(after, "takes", z)
                points.append(point + more + last + (lemma2c(after) if rho else 0))
            elif rho and (kind, a) == ("bares", rho):
                after, last = bob(after, "takes", rho)
                for kind2, a2, after2, more2 in alice(after):
                    if (kind2, a2) == ("bares", r):
                        points.append(point + more + last + more2)
                    elif (kind2, a2) == ("takes", s):
                        after2, last2 = bob(after2, "takes", z)
                        points.append(point + more + last + more2 + last2)
                    else:
                        no_answer("Claim 4, sigma gone", after, kind2, a2)
            elif (kind, a) == ("bares", r):
                if not rho:
                    points.append(point + more)
                    continue
                after, last = bob(after, "bares", rho)
                for kind2, a2, after2, more2 in alice(after):
                    if (kind2, a2) == ("takes", rho):
                        after2, last2 = bob(after2, "takes", r)
                    elif (kind2, a2) == ("takes", s):
                        after2, last2 = bob(after2, "takes", rho)
                    else:
                        no_answer("Claim 4, sigma gone", after, kind2, a2)
                    points.append(point + more + last + more2 + last2)
            else:
                no_answer("Claim 4, sigma gone", position, kind, a)
        return worth(points, promised, "Claim 4", position)
    position, point = bob(position, "bares", sigma)
    for kind, a, after, more in alice(position):
        if kind == "bares" and a in (r, s):
            after, last = bob(after, "takes", sigma)
            points.append(point + more + last)
        elif (kind, a) == ("takes", sigma):
            points.append(point + more + claim4(after))
        elif rho and (kind, a) == ("bares", rho):
            after, last = bob(after, "takes", rho)
            for kind2, a2, after2, more2 in alice(after):
                if kind2 == "bares" and a2 in (r, s):
                    points.append(point + more + last + more2)
                elif (kind2, a2) == ("takes", sigma):
                    points.append(point + more + last + more2 + claim4(after2))
                else:
                    no_answer("Claim 4, sigma there", after, kind2, a2)
        else:
            no_answer("Claim 4, sigma there", position, kind, a)
    return worth(points, promised, "Claim 4", position)


def decoy(position, y, he_wins_y, she_bares):
    """Alice has just bared y. he_wins_y(position) gives the further points once Bob has taken y. If Alice leaves the
    decoy xi alone, she bares another vertex a, and she_bares(position, a, xi) gives the further points."""
    r, s, rho, sigma, common = two_y(position)
    xi = rho if y == r else sigma
    if not xi:
        position, point = bob(position, "takes", y)
        return point + he_wins_y(position)
    position, point = bob(position, "bares", xi)
    points = []
    for kind, a, after, more in alice(position):
        if (kind, a) == ("takes", xi):
            after, last = bob(after, "takes", y)
            points.append(point + more + last + he_wins_y(after))
        elif kind == "bares":
            points.append(point + more + she_bares(after, a, xi))
        else:
            no_answer("the decoy", position, kind, a)
    return min(points)


def takes_decoy(position, a, xi):
    return bob(position, "takes", xi)[1]


@lru_cache(None)
def lemma4i(position):                                         # Alice to move
    r, s, rho, sigma, common = two_y(position)
    need(full(position) and common, "conditions of Lemma 4(i)")
    points = []
    for kind, a, after, point in alice(position):
        if a[0] == "y":
            points.append(point)
        elif a in common and len(common) == 1:
            points.append(point + claim4(after))
        else:
            after, more = bob(after, "takes", a)
            points.append(point + more)
    return worth(points, 1, "Lemma 4(i)", position)


@lru_cache(None)
def lemma4ii(position):                                        # Alice to move
    need(full(position) and len(side(position, "x")) >= 4, "conditions of Lemma 4(ii)")
    points = []
    for kind, a, after, point in alice(position):
        if a[0] == "x":
            after, more = bob(after, "takes", a)
            points.append(point + more + lemma4i(after))
        else:
            points.append(point + decoy(after, a, lemma2c, takes_decoy))
    return worth(points, 2, "Lemma 4(ii)", position)


@lru_cache(None)
def lemma4iii(position):                                       # Alice to move
    r, s, rho, sigma, common = two_y(position)
    need(full(position) and len(side(position, "x")) >= 3 and r == "y1", "conditions of Lemma 4(iii)")
    points = []
    for kind, a, after, point in alice(position):
        if a in common and len(common) == 1:
            need(rho and sigma, "rho and sigma are there in Lemma 4(iii)")
            points.append(point + claim4(after))
        elif a[0] == "x":
            after, more = bob(after, "takes", a)
            points.append(point + more + lemma4i(after))
        elif a == "y1":
            points.append(point + decoy(after, a, lambda rest: 0, takes_decoy))
        else:
            points.append(point + decoy(after, a, lemma2c, takes_decoy))
    return worth(points, 2, "Lemma 4(iii)", position)


@lru_cache(None)
def lemma4iv(position):                                        # Alice to move
    r, s, rho, sigma, common = two_y(position)
    need(full(position) and len(side(position, "x")) >= 4 and r == "y1", "conditions of Lemma 4(iv)")

    def she_bares(y, he_wins_y):
        def answer(position, a, xi):                           # a is bared, y and xi are bare, Bob to move
            if a[0] == "y":
                return takes_decoy(position, a, xi)
            position, point = bob(position, "takes", a)
            points = []
            for kind, b, after, more in alice(position):
                if (kind, b) == ("takes", xi):
                    after, last = bob(after, "takes", y)
                    points.append(point + more + last + he_wins_y(after))
                else:
                    points.append(point + more + takes_decoy(after, b, xi))
            return min(points)
        return answer

    points = []
    for kind, a, after, point in alice(position):
        if a[0] == "x":
            after, more = bob(after, "takes", a)
            points.append(point + more + lemma4iii(after))
        elif a == "y1":
            points.append(point + decoy(after, a, lemma2c, she_bares(a, lambda rest: 0)))
        else:
            points.append(point + decoy(after, a, lemma2d, she_bares(a, lemma2c)))
    return worth(points, 3, "Lemma 4(iv)", position)


# ---- the proof for the family, Theorem 1 in the paper

def theorem1(m):
    """Plays the whole game on G_m. Returns the least number of points of Bob and the number of ends of the first phase."""
    core = frozenset(letter + str(i) for letter in "xy" for i in range(1, m + 1))
    ends = {}

    @lru_cache(None)
    def first_phase(position):                                 # Alice to move
        a, b = len(side(position, "x")), len(side(position, "y"))
        need(full(position), "the first phase needs a full position")
        if min(a, b) == 2:
            ends[position] = 1
            y1 = "y1" in position[0]
            if a == 2:
                return lemma3(position)
            return (lemma4iv if y1 and a >= 4 else lemma4iii if y1 else lemma4ii if a >= 4 else lemma4i)(position)
        points = []
        for kind, v, after, point in alice(position):
            after, more = bob(after, "takes", v)
            points.append(point + more + first_phase(after))
        return min(points)

    return first_phase((core, core)), len(ends)


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for m in range(4, top + 1):
        points, ends = theorem1(m)
        need(points >= m + 1, "for m = %d Bob gets only %d points" % (m, points))
        print("m = %d: Bob always gets at least %d points, so at least %d of %d (%d positions after the first phase)"
              % (m, points, m + points, 4 * m + 1, ends))
    print("CONFIRMED: the proof answers every move of Alice, and Bob gets what it promises.")


if __name__ == "__main__":
    main()
