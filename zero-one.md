# With weights 0 and 1 no counterexample is smaller than the board zero-one

By Dylan Ireland, December 2026. Not peer reviewed.

The [README](README.md) has the game, the conjecture and the board zero-one with 20 vertices, all weights 0
or 1, on which the first player gets 4 of 9. This page shows:

Theorem. No counterexample to the conjecture with weights 0 and 1 has fewer than 20 vertices, and the board
zero-one is the only one with 20 vertices, up to the names of the vertices.

The proof has two parts, an argument and a computation. The argument is essentially that of L. Hollom
([On conjectures concerning the graph grabbing game](https://arxiv.org/abs/2311.02109), proof of Theorem 3.1),
who used it for graphs that are not bipartite. The first player is called Alice and the second player Bob. A
non-cut vertex of a connected graph is a vertex whose removal leaves the graph connected, and a cut vertex is
one whose removal does not.

## 1. What a smallest counterexample looks like

Lemma A. Let G be a counterexample with weights 0 and 1 such that no counterexample with these weights has fewer
vertices. Then there is a connected bipartite graph H such that G arises from H by attaching one leaf to every
non-cut vertex of H. The leaves have weight 0, the non-cut vertices of H have weight 1, and its cut vertices have weight 0 or 1.
The number of cut vertices of H is even, and the total weight is odd.

Proof. Let d be the largest number such that Alice can end the game on G at least d ahead of Bob. G is a
counterexample, so d < 0. If Alice removes a vertex v and Bob answers with u, what is left is empty or a smaller
connected bipartite graph with an even number of vertices, and there Alice can secure half. So from there on she
does not fall further behind.

1. Every non-cut vertex of G has weight 0. If a non-cut vertex v had weight 1, Alice would begin with v. Bob's
   answer is worth at most 1, and after that she does not fall behind. This contradicts d < 0.
2. d = -1, and the total weight is odd. Alice begins with any non-cut vertex. Bob's answer is worth at most 1,
   so d >= -1. The total weight is odd or even together with d.
3. Every non-cut vertex v of G is a leaf, its neighbor u has weight 1 and no other leaf, and G without u and v is
   connected. If Alice begins with v, she collects 0. Since d < 0, Bob has an answer u of weight 1. By step 1, u is a
   cut vertex of G. So G without u is not connected, but G without u and v is. Hence u is the only neighbor of v.
   If u had another leaf, then G without u and v would be that leaf alone, and G would have three vertices.

Now let H be G without its leaves. H is connected and bipartite, and all its vertices are cut vertices of G. Let u
be a vertex of H. If u has a leaf v in G, then u has weight 1, and H without u is connected, because it is the
connected graph "G without u and v" with further leaves removed. If u has no leaf in G, then G without u is not
connected, and each of its parts contains a vertex of H, so H without u is not connected either. So the vertices
of H that have a leaf in G are exactly the non-cut vertices of H. If j is their number, G has |H| + j vertices.
This is even, so |H| - j, the number of cut vertices of H, is even too. QED

## 2. Listing the graphs H

Let j be the number of non-cut vertices of H, so G has |H| + j vertices. On a graph with two vertices Alice takes the
heavier one. Therefore G has more than two vertices, H has at least two, and j >= 2, because the leaves of a
spanning tree of H are non-cut vertices of H. If G has at most 20 vertices, H has at most 18. We need the graphs H
with at most 11 vertices, and larger ones only with few non-cut vertices.

Lemma B. If v is a non-cut vertex of a connected graph H, then H without v has at most as many non-cut vertices
as H.

Proof. Let u be a non-cut vertex of H without v, but a cut vertex of H. Then H without u is not connected, and
H without u and v is. So u is the only neighbor of v in H. There is at most one such u, and v itself is lost. QED

So all connected bipartite graphs with n vertices and at most K non-cut vertices arise from those with n - 1
vertices and at most K non-cut vertices by adding one vertex and joining it to some vertices of one side.

## 3. The computation

Two programs, [search1.cpp](search/search1.cpp) and [search2.cpp](search/search2.cpp), list all connected
bipartite graphs H with 2 to 11 vertices and all those with n = 12 to 18 vertices and at most 20 - n non-cut
vertices, one from each class of isomorphic graphs. They keep those for which G has an even number of vertices, at
most 20, and solve the game on G for the possible weights of the cut vertices. The first program does this for the
weights with an odd total, which is enough by Lemma A. The second does it for all weights.

| Vertices of H | Non-cut vertices of H | Graphs H | Kept | Games with an odd total (search1) | Games with any total (search2) | Alice gets less than half |
| :-: | --- | --: | --: | --: | --: | :-: |
| 2 to 11 | any number | 30,613 | 10,075 | 38,061 | 76,972 | 1 |
| 12 | at most 8 | 14,879 | 10,838 | 128,800 | 257,600 | 0 |
| 13 | at most 7 | 11,459 | 8,847 | 347,136 | 694,272 | 0 |
| 14 | at most 6 | 5,735 | 4,752 | 670,464 | 1,340,928 | 0 |
| 15 | at most 5 | 1,714 | 1,507 | 796,160 | 1,592,320 | 0 |
| 16 | at most 4 | 293 | 274 | 567,296 | 1,134,592 | 0 |
| 17 | at most 3 | 22 | 21 | 172,032 | 344,064 | 0 |
| 18 | at most 2 | 1 | 1 | 32,768 | 65,536 | 0 |

The one case is the board zero-one. [same_board.py](search/same_board.py) finds the names that make the two equal.
This proves the theorem. It rests on Lemmas A and B and on this computation. QED

To repeat the computation:

    sh search/run.sh

It builds both programs, makes the eight runs with each of them and compares the results with
[expected1.txt](search/expected1.txt) and [expected2.txt](search/expected2.txt). It needs a C++17 compiler,
Python 3 and about four minutes on one processor core: half a minute for the first program and about three minutes
for the second (AMD Ryzen 7 5800X).

The two programs have no code in common, but the second was written with knowledge of the first and follows the
same plan. Two checks from outside: the numbers of connected bipartite graphs with 2 to 11 vertices that they find
(1, 1, 3, 5, 17, 44, 182, 730, 4032, 25598) are those of sequence [A005142](https://oeis.org/A005142) in the OEIS. And
the graphs H with 17 and 18 vertices in the list are all trees, so there G is a tree as well, and the result agrees
with the theorem of D. E. Seacrest and T. Seacrest that the conjecture holds for trees ([Grabbing the
gold](https://doi.org/10.1016/j.disc.2012.01.010)).

## 4. The conjecture of Eoh and Choi

Conjecture 3.1 of S. Eoh and J. Choi ([The graph grabbing game on {0,1}-weighted
graphs](https://arxiv.org/abs/1810.03121), numbering of the arXiv version) says: if no induced subgraph of a graph is an
odd cycle with a leaf on every vertex, then on each of its connected induced subgraphs with an even number of vertices
and for all weights 0 and 1 the first player can secure half. (The converse is a theorem of theirs.) The board zero-one
refutes this, because it is bipartite and has no odd cycle at all. It is also the smallest counterexample to this
conjecture, and the only one with 20 vertices. The argument is again from Hollom's proof of Theorem 3.1.

Proof. Let G be a counterexample to this conjecture such that none has fewer vertices. Then G itself is connected and has
an even number of vertices, and there are weights 0 and 1 for which Alice cannot secure half on G. The steps 1 to 3 in
the proof of Lemma A do not need that G is bipartite. They need that Alice can secure half on what is left after two
moves, and this is true here, because what is left has fewer vertices and no such induced subgraph either. So every
non-cut vertex of G is a leaf.

Suppose that G is not bipartite, and let C be a shortest odd cycle in G. It has no chord, because a chord would give a
shorter odd cycle. No vertex of C is a leaf, so each vertex x of C is a cut vertex of G. For each x choose a neighbor x'
of x in a part of "G without x" that does not contain the rest of C. Then x' is adjacent to no other vertex of C. For
another vertex z of C the chosen z' is adjacent to z, so in "G without x" it is in the part that contains the rest of C,
and x' is neither equal nor adjacent to z'. So C together with the chosen neighbors is an odd cycle with a leaf on every
vertex, and an induced subgraph of G. But G has no such induced subgraph. Hence G is bipartite. It is a counterexample
with weights 0 and 1 to the conjecture of D. E. Seacrest and T. Seacrest, and none is smaller, so the theorem above
applies. QED
