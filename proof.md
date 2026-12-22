# The family works for every m >= 4

By Dylan Ireland, December 2026. Not peer reviewed.

This is a self-contained proof that the boards of the family in the [README](README.md) are
counterexamples to the graph grabbing conjecture for every m >= 4. The first player is called Alice and
the second player Bob.

## 1. The game and the statement

The game. G is a connected graph with a weight w(v) >= 0 on every vertex. Two players, Alice and Bob,
move alternately, Alice first. A move removes one vertex of the current graph and adds its weight to
the mover's total. A vertex may be removed only if the graph that remains is connected (the graph
with one vertex and the empty graph count as connected). The game ends when no vertex is left.

Conjecture (D. E. Seacrest and T. Seacrest 2012, Conjecture 5). If G is connected, bipartite and has an
even number of vertices, Alice can collect at least half of the total weight.

The graphs. Let m >= 3. The graph G_m has 4m vertices:

- core vertices x_1, ..., x_m and y_1, ..., y_m, where x_i is adjacent to y_j exactly when i != j;
- for every core vertex v one more vertex, the leaf of v, adjacent to v only.

The core is the complete bipartite graph K(m,m) minus a perfect matching. For m = 4 it is the graph
of the 3-dimensional cube. G_m is connected (m >= 3) and bipartite: one class consists of all x_i and
the leaves of all y_i, the other of all y_i and the leaves of all x_i.

The weights.

| vertex | weight |
|---|---|
| x_i (all i) | 2 |
| leaf of x_i | 1 |
| y_1 | 2 |
| y_i for i >= 2 | 1 |
| leaf of y_i (all i) | 0 |

The total is 2m + m + 2 + (m - 1) = 4m + 1.

Theorem. For every m >= 4, Bob has a strategy on G_m that collects at least 2m + 1. So Alice gets at
most 2m, less than half of 4m + 1, and the conjecture fails for each of these graphs. The smallest
case is m = 4: 16 vertices, total 17, Alice 8, Bob 9.

(For m = 3 the statement is false: Alice gets 7 of 13.)

## 2. Counting points instead of weights

Each player removes exactly 2m vertices. Subtract 1 from every weight: this lowers both totals by 2m
and does not change the difference. The new weights are

- +1 on every x_i and on y_1 (these are the m + 1 heavy vertices),
- -1 on the leaf of every y_i (m vertices),
- 0 on all other vertices (the leaves of the x_i, and y_2, ..., y_m).

Definition. Bob scores a point when

- Bob removes a heavy vertex (some x_i, or y_1), or
- Alice removes the leaf of some y_i.

Lemma 0. If Bob scores s points in the whole game, then (Alice's total) - (Bob's total) = 2m + 1 - 2s.

Proof. Let h be the number of heavy vertices Bob removes and l the number of leaves of y's that Alice
removes, so s = h + l. In the new weights Alice has (m + 1 - h) - l and Bob has h - (m - l). The
difference is 2m + 1 - 2h - 2l. QED

So the theorem is equivalent to: Bob can score at least m + 1 points. (Then the difference is at
most -1, and since the totals add up to 4m + 1, Bob has at least 2m + 1.)

Points are never lost. Below, "a position is worth at least k" means: from that position on, Bob has
a strategy that scores at least k further points whatever Alice does. All such statements count
points by the definition above, whichever vertices are still present.

## 3. Positions and legal moves

In every position of the game the remaining core vertices induce a connected graph, which we call
the core of the position, and every remaining leaf is attached to a remaining core vertex. (The only
exception is the very last move of the game, see (L3) below.) A remaining core vertex either still
has its leaf or is bare. Two core vertices x_i, y_i with the same index are partners; they are not
adjacent.

Legal moves in a position whose core H has at least two vertices:

- (L1) Any remaining leaf may be removed. This turns its core vertex bare.
- (L2) A bare core vertex v may be removed exactly when H - v is connected. We then call v removable.
- A core vertex that still has its leaf may not be removed, since its leaf would be cut off.

- (L3) If the core is a single vertex v: if v is bare it is removed and the game ends; if v has its
  leaf, the mover may remove the leaf or v itself (then the other player removes the leaf).
  No argument below continues into such a position, so (L3) is recorded only for completeness.

A full position is a position in which every core vertex has its leaf and Alice is to move.

(F) In a full position with at least two core vertices Alice must remove a leaf. If it is the leaf
of a y, Bob scores a point at once. If it is the leaf of an x, that x is now bare; if it is
removable, Bob removes it and scores a point.

## 4. Lemma 1: the core is a star

Suppose the core is a star: one side consists of a single vertex c (the center), the other side has
t >= 1 vertices, all adjacent to c (so the partner of c is absent). A bare vertex other than c is
always removable. A bare c is removable exactly when t = 1.

Lemma 1.
- (a) c is an x, full position: worth at least 1.
- (b) c is a bare x, exactly one y is bare, the other t - 1 >= 1 y's have their leaves, Alice to
  move: worth at least 1.
- (c) c is a y, full position: worth at least 1.
- (d) c = y_1, t >= 2, full position: worth at least 2.

Proof. Let S(t) be the position: c is a bare x, all t y's have their leaves, Bob to move. We show by
induction on t that S(t) and, for t >= 2, the position in (b) are worth at least 1.

S(1): c is removable. Bob removes it and scores.

S(t), t >= 2: Bob removes the leaf of one y, call it y'. The position is now the one in (b).

(b), t >= 2: the legal moves of Alice are: the leaf of one of the t - 1 >= 1 y's that have one (Bob
scores), or the bare y (the position becomes S(t - 1), worth at least 1 by induction). The center is
not removable because t >= 2.

(a): Alice must remove a leaf, by (F). The leaf of a y: Bob scores. The leaf of c: the position is S(t).

(c): Alice must remove a leaf. The leaf of c: Bob scores. The leaf of an x: that x is bare and
removable, Bob removes it and scores.

(d): Alice must remove a leaf.
- The leaf of an x: Bob removes that x and scores. What remains is a full position with center y_1 and
  t - 1 >= 1 x's, worth at least 1 by (c). Total 2.
- The leaf of y_1: Bob scores. Let T(t) be the position now reached: y_1 bare in the center, all t x's
  with their leaves, Bob to move. We show by induction that T(t) is worth at least 1, which gives
  total 2.
  T(1): y_1 is removable, Bob removes it and scores.
  T(t), t >= 2: Bob removes the leaf of one x, call it x'. Alice's legal moves: x' itself (the
  position becomes T(t - 1)), or the leaf of another x (then Bob removes x', which is still removable,
  and scores). The center is not removable because t >= 2. QED

## 5. Lemma 2: two x's are left

Suppose the core has exactly two x's, x_p and x_q, and b >= 1 y's. Write

- alpha = y_q, the partner of x_q. If present it is adjacent to x_p only.
- beta = y_p, the partner of x_p. If present it is adjacent to x_q only.
- The other y's are adjacent to both x_p and x_q. Call them common; let k be their number.

The core is connected, so k >= 1. Let u(k) = min(k, 2). Which bare vertices are removable:

- x_p is removable exactly when alpha is absent; x_q exactly when beta is absent.
- alpha and beta are always removable (they have one neighbor).
- a common y is removable exactly when k >= 2.

Lemma 2. A full position with exactly two x's and b >= 3 y's is worth at least 2. If b >= 4 and the
partners of both x's are present, it is worth at least 3.

This follows from the four claims K, N, N', M below: with no partner present, K with k = b >= 3 gives 2;
with one partner present, N with k = b - 1 >= 2 gives 2; with both present, M (everything with its
leaf) gives u(b - 2) + 1, which is 2 for b = 3 and 3 for b >= 4.

Claim K(k). alpha and beta absent, k >= 1 common y's, full position: worth at least u(k).

Proof, by induction on k. Alice must remove a leaf.
- The leaf of x_p (the same for x_q): x_p is removable because alpha is absent. Bob removes it and
  scores. What remains is a full position whose core is a star with center x_q and k y's; by
  Lemma 1(a) it is worth 1. Total 2 >= u(k).
- The leaf of a common y, say z: Bob scores. If k = 1 this is u(1) = 1 and we are done. If k >= 2, z is
  removable; Bob removes it and the position is K(k - 1), worth at least 1. Total 2. QED

Claim N'(k). alpha present, beta absent, k >= 1; x_p and alpha are bare, x_q and all common y's have
their leaves; Alice to move: worth at least u(k).

Proof, by induction on k. The bare vertices are x_p (not removable, since alpha is present) and alpha
(removable). Alice's legal moves:
- alpha: now x_p is removable; Bob removes it and scores. What remains is a full position, a star with
  center x_q and the k common y's; by Lemma 1(a) worth 1. Total 2.
- the leaf of x_q: x_q is removable because beta is absent. Bob removes it and scores. What remains is
  a star with bare center x_p, the bare alpha and k >= 1 common y's with leaves, Alice to move; by
  Lemma 1(b) worth 1. Total 2.
- the leaf of a common y, say z: Bob scores. If k = 1, done. If k >= 2, Bob removes z and the position
  is N'(k - 1), worth at least 1. Total 2. QED

Claim N(k). Exactly one of alpha, beta present, say alpha; k >= 1; full position: worth at least u(k).

Proof, by induction on k. Alice must remove a leaf.
- The leaf of x_q: x_q is removable. Bob removes it and scores. What remains is a full position, a
  star with center x_p and the y's alpha and the k common ones; Lemma 1(a) gives 1. Total 2.
- The leaf of alpha: Bob scores. alpha is removable; Bob removes it. The position is K(k), worth u(k).
- The leaf of a common y, say z: Bob scores. If k = 1, done. If k >= 2, Bob removes z; the position is
  N(k - 1), worth at least 1. Total 2.
- The leaf of x_p: Bob removes the leaf of alpha. The position is N'(k), worth u(k). QED

Claim M. alpha and beta both present and in the same state (both with leaf, or both bare); x_p and
x_q in the same state; all k >= 1 common y's have their leaves; Alice to move. The position is worth
at least u(k) if alpha and beta are bare, and at least u(k) + 1 if they have their leaves.

Proof, by induction on the number of remaining vertices. Neither x_p nor x_q is removable (alpha and
beta are present). Alice's legal moves:

1. The leaf of x_p or of x_q (if they have leaves): Bob removes the leaf of the other one. This is a
   position of type M with the same k and the same state of alpha and beta, so the same bound.
2. The leaf of alpha or of beta (if they have leaves): Bob scores, and removes the leaf of the other
   one. The new position is of type M with alpha, beta bare, worth u(k). Total u(k) + 1.
3. The leaf of a common y, say z: Bob scores.
   - If k >= 2: z is removable, Bob removes it. The new position is of type M with k - 1 common y's and
     the same states, worth u(k - 1), plus 1 if alpha, beta have leaves. Since 1 + u(k - 1) >= u(k),
     the bound holds.
   - If k = 1 and alpha, beta are bare: the bound is u(1) = 1, reached.
   - If k = 1 and alpha, beta have their leaves: the bound is 2, so one more point is needed. Now z is
     bare and not removable, and Bob is to move.
     If x_p, x_q have their leaves, Bob removes the leaf of x_p. Alice's legal moves are the leaves
     of x_q, alpha, beta (no bare vertex is removable). The leaf of alpha or beta gives the point.
     Otherwise she removes the leaf of x_q.
     So assume x_p, x_q, z are bare, alpha and beta have their leaves, Bob to move. Bob removes the
     leaf of alpha. Alice's legal moves: the leaf of beta (Bob scores), or alpha (then x_p is
     removable, Bob removes it and scores). Nothing else is removable.
4. alpha, if alpha and beta are bare (the case of beta is the same with p and q exchanged):
   - If x_p, x_q are bare: x_p is now removable, Bob removes it and scores. What remains is a star with
     bare center x_q, the bare beta and k >= 1 common y's with leaves, Alice to move; Lemma 1(b) gives
     1. Total 2 >= u(k).
   - If x_p, x_q have their leaves: Bob removes beta. The position is K(k), worth u(k). QED

## 6. Lemma 3: two y's are left

Suppose the core has exactly two y's, y_r and y_s, and a >= 1 x's. Write

- rho = x_s, the partner of y_s. If present it is adjacent to y_r only.
- sigma = x_r, the partner of y_r. If present it is adjacent to y_s only.
- The other x's are adjacent to both; call them common, and let k be their number.

The core is connected, so k >= 1. Which bare vertices are removable:

- y_r is removable exactly when rho is absent; y_s exactly when sigma is absent.
- rho and sigma are always removable.
- a common x is removable exactly when k >= 2.

Lemma 3. Consider a full position with exactly two y's and a x's.
- (i) If a >= 3, it is worth at least 1.
- (ii) If a >= 4, it is worth at least 2.
- (iii) If a >= 3 and one of the two y's is y_1, it is worth at least 2.
- (iv) If a >= 4 and one of the two y's is y_1, it is worth at least 3.

In (iii) and (iv), and in Claims Q and P below whenever y_1 is present, we name the y's so that
y_r = y_1.

Claim Q. Suppose k = 1, sigma is absent, the common x (call it w) is bare, y_r and y_s have their
leaves, rho is absent or has its leaf, and Bob is to move. Then the position is worth at least 1.
If rho is present and y_r = y_1, it is worth at least 2.

Proof. Bob removes the leaf of y_s. Now w is not removable, y_s is removable (sigma is absent).
Alice's legal moves:
- y_s: Bob removes w (the rest, y_r alone or y_r with rho, is connected) and scores. If rho is
  present, the position is full with core y_r, rho; by (F) Alice removes the leaf of y_r (a point) or
  the leaf of rho, and then Bob removes rho (a point). So: 1 point, and 2 if rho is present.
- the leaf of rho (if rho is present): Bob removes rho and scores. Now w and y_s are bare and y_r has
  its leaf. Alice's legal moves: y_s (then Bob removes w and scores), or the leaf of y_r (Bob scores);
  w is not removable. Total 2.
- the leaf of y_r: Bob scores. If rho is absent we stop with 1 point. If rho is present, Bob removes
  the leaf of rho. If Alice now removes rho, y_r becomes removable and Bob removes it; this is a
  second point when y_r = y_1. If Alice makes any other move (the only one is y_s), rho is still
  removable; Bob removes it and scores. So: 1 point, and 2 if rho is present and y_r = y_1. QED

Claim P. Suppose k = 1, the common x (call it w) is bare, everything else has its leaf, and Bob is
to move. Then the position is worth at least 1. If rho and sigma are both present and y_r = y_1, it
is worth at least 2.

Proof. If sigma is absent this is Claim Q (the second statement does not apply). Let sigma be
present. Bob removes the leaf of sigma. Now w is not removable and sigma is. Alice's legal moves:
- the leaf of y_r or y_s: Bob scores, then removes sigma and scores again. Total 2.
- sigma: the position is the one of Claim Q: at least 1, and at least 2 if rho is present and y_r = y_1.
- the leaf of rho (if rho is present): Bob removes rho and scores. Now w and sigma are bare, y_r and
  y_s have their leaves. Alice's legal moves: the leaf of y_r or y_s (Bob scores, total 2), or
  sigma (then the position is that of Claim Q with rho absent, worth 1, total 2). QED

Proof of (i). Alice must remove a leaf, by (F). If it is the leaf of a y, Bob scores. If it is the
leaf of a removable x, Bob removes that x and scores. The only x that is not removable is the common
one when k = 1; if Alice removes its leaf the position is that of Claim P, worth 1.

The same argument shows: (i') a full position with exactly two y's and any number a >= 1 of x's is
worth at least 1. (Only connectedness of the core was used.)

Proof of (ii). Here a >= 4, so k >= 2 and every x is removable once bare. Alice must remove a leaf.
- The leaf of an x: Bob removes that x and scores. What remains is a full position with two y's and
  a - 1 >= 3 x's, worth 1 by (i). Total 2.
- The leaf of a y. By symmetry say y_r. Bob scores.
  If rho is absent, y_r is removable; Bob removes it. What remains is a full position, a star with
  center y_s; Lemma 1(c) gives 1. Total 2.
  If rho is present, Bob removes the leaf of rho. If Alice removes rho, then y_r is removable, Bob
  removes it, and Lemma 1(c) gives 1 as before; total 2. If Alice does anything else, it is a leaf
  (the bare y_r is not removable while rho is present), so rho is still there; Bob removes rho and
  scores. Total 2.

Proof of (iii). Here y_r = y_1 and a >= 3. Alice must remove a leaf.
- The leaf of a removable x: Bob removes that x and scores. What remains is a full position with two
  y's and a - 1 >= 2 x's, worth 1 by (i'). Total 2.
- The leaf of an x that is not removable: then k = 1, and since a >= 3 both rho and sigma are present.
  The position is that of Claim P with y_r = y_1, worth 2.
- The leaf of y_1: Bob scores. If rho is absent, y_1 is removable, Bob removes it and scores. If rho is
  present, Bob removes the leaf of rho; if Alice removes rho, Bob removes y_1 and scores; if she does
  anything else (a leaf), Bob removes rho and scores. Total 2.
- The leaf of y_s: Bob scores. If sigma is absent, Bob removes y_s; what remains is a full position, a
  star with center y_1, worth 1 by Lemma 1(c). If sigma is present, Bob removes the leaf of sigma; if
  Alice removes sigma, Bob removes y_s and Lemma 1(c) gives 1; if she does anything else (a leaf), Bob
  removes sigma and scores. Total 2.

Proof of (iv). Here y_r = y_1 and a >= 4, so k >= 2 and every x is removable once bare. Alice must
remove a leaf.
- The leaf of an x: Bob removes that x and scores. What remains is a full position with two y's, one
  of them y_1, and a - 1 >= 3 x's, worth 2 by (iii). Total 3.
- The leaf of y_1: Bob scores (1 so far).
  If rho is absent: Bob removes y_1 and scores (2). What remains is a full position, a star with center
  y_s; Lemma 1(c) gives 1. Total 3.
  If rho is present: Bob removes the leaf of rho. The bare vertices are y_1 (not removable) and rho.
  Alice's legal moves:
  - rho: Bob removes y_1 and scores (2); then Lemma 1(c) for the star with center y_s gives 1. Total 3.
  - the leaf of y_s: Bob scores (2), then removes rho and scores (3).
  - the leaf of another x, say z: z is removable (it is sigma, or common with k >= 2); Bob removes it
    and scores (2). Now the bare vertices are again y_1 and rho. If Alice removes rho, Bob removes y_1
    and scores (3). If she does anything else, Bob removes rho and scores (3).
- The leaf of y_s: Bob scores (1 so far).
  If sigma is absent: Bob removes y_s. What remains is a full position, a star with center y_1 and
  a >= 4 x's; Lemma 1(d) gives 2. Total 3.
  If sigma is present: Bob removes the leaf of sigma. The bare vertices are y_s (not removable) and
  sigma. Alice's legal moves:
  - sigma: Bob removes y_s. What remains is a full position, a star with center y_1 and a - 1 >= 3 x's;
    Lemma 1(d) gives 2. Total 3.
  - the leaf of y_1: Bob scores (2), then removes sigma and scores (3).
  - the leaf of another x, say z: Bob removes z and scores (2). Now the bare vertices are y_s and
    sigma. If Alice removes sigma, Bob removes y_s; what remains is a full position, a star with
    center y_1 and a - 2 >= 2 x's, worth 1 by Lemma 1(c). Total 3. If she does anything else, Bob
    removes sigma and scores (3). QED

## 7. Proof of the theorem

Let m >= 4. Bob plays in two phases.

Phase 1. The game starts in a full position with m x's and m y's. As long as the position is full
and both sides of the core have at least 3 vertices, Alice must remove a leaf (by (F)), and Bob
answers by removing the core vertex v that has just become bare.

This is legal: after removing v, one side of the core has at least 2 vertices and the other at least
3, and every core vertex is non-adjacent to at most one vertex of the other side. So every remaining
vertex has a neighbor, and any two vertices on the side with at least 2 vertices have a common
neighbor on the side with at least 3. The core stays connected.

Each such round scores at least one point: if v is a y, Alice removed the leaf of a y; if v is an x,
Bob removed an x. If v = y_1 the round scores two points. After each round the position is full
again. Phase 1 ends when one side has exactly 2 vertices; the other side then has at least 3,
because only one vertex leaves the core in each round.

Let a x's and b y's be left at that moment. Phase 1 had 2m - a - b rounds, so Bob has at least
2m - a - b points, and one more if y_1 is gone.

Phase 2. The position is full, and Bob continues with the strategy of Lemma 2 or Lemma 3.

- a = 2 and b = m. Phase 1 gave m - 2 points. All y's are present, in particular the partners of the
  two x's, and b >= 4. Lemma 2 gives 3 more. Total m + 1.
- a = 2 and 3 <= b <= m - 1. Phase 1 gave at least m - 1. Lemma 2 gives 2 more. Total at least m + 1.
- b = 2, y_1 is gone, a = m. Phase 1 gave (m - 2) + 1. Since a >= 4, Lemma 3(ii) gives 2. Total m + 1.
- b = 2, y_1 is gone, 3 <= a <= m - 1. Phase 1 gave at least (m - 1) + 1. Lemma 3(i) gives 1. Total at
  least m + 1.
- b = 2, y_1 is present, a = m. Phase 1 gave m - 2. Lemma 3(iv) gives 3. Total m + 1.
- b = 2, y_1 is present, 3 <= a <= m - 1. Phase 1 gave at least m - 1. Lemma 3(iii) gives 2. Total at
  least m + 1.

In every case Bob scores at least m + 1 points. By Lemma 0, Alice's total minus Bob's total is at
most -1, so Bob collects at least 2m + 1 of 4m + 1. QED

## 8. Remarks

1. The bound is exact for m = 4, 5 and 6: with best play Alice gets exactly 2m there, as
   `python3 verify.py --family 6` shows.
2. Where m >= 4 is used: in the first, third and fifth case of phase 2, to have b >= 4 or a >= 4. For
   m = 3 the solver in [verify.py](verify.py) gives Alice 7 of 13.
3. Without the extra weight on y_1 (all y_i of weight 1, total 4m) the game is a tie for m = 4, 5 and 6,
   by the same solver. The single heavier vertex is what tips it.
4. No step of the proof depends on a computation. For m = 4, 5 and 6 verify.py confirms the theorem.
