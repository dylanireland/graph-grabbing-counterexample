# A counterexample to the graph grabbing conjecture

By Dylan Ireland, December 2026. Not peer reviewed. Corrections are welcome: please open an issue.

In 2012 D. E. Seacrest and T. Seacrest conjectured that the first player of the graph grabbing game can
always collect at least half of the total weight on a connected bipartite graph with an even number of
vertices. That is false. On the cube with one extra vertex at each corner, weighted as in the picture,
the first player collects 8 of 17 and the second player collects 9. The cube is the first of infinitely
many counterexamples ([proof](proof.md)).

<p align="center">
  <img src="cube.svg" width="440" alt="The cube with a leaf on every corner. The numbers in the circles are the weights, and the three digits next to a corner are its name.">
</p>

## The game

A connected graph has a weight of at least 0 on every vertex. Two players take turns. A move removes one
vertex and collects its weight, and the vertices that are left must still be connected. The game ends
when no vertex is left. Each player wants to collect as much weight as possible.

## The conjecture

A graph is bipartite if its vertices can be colored with two colors so that every edge joins two
different colors, like blue and yellow in the picture. Conjecture 5 in *Grabbing the gold* [1] says that
on a connected bipartite graph with an even number of vertices the first player can secure at least half
of the weight. The authors prove this for trees, and they write that they know of no bipartite graph of
this kind where it fails. Later papers state the conjecture in the same way [2, 3, 4].

## The counterexample

Two corners of the cube are joined when their names differ in one digit. Each corner also has a leaf, a
vertex that is joined to that corner only. That makes 16 vertices with a total weight of 17.

| | blue | blue | blue | blue | yellow | yellow | yellow | yellow |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Corner | 000 | 011 | 101 | 110 | 001 | 010 | 100 | 111 |
| Weight of the corner | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 |
| Weight of its leaf | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

With best play on both sides the first player gets 8 and the second player 9. The first move has to take
a leaf, because taking a corner would cut off its leaf. All eight leaves give the same result.

## Check it

    python3 verify.py

This needs Python 3.8 or later, no other packages and about a second. The program knows only the rules.
It goes through every set of vertices that can be left at some moment, 5,480 for the cube, and works out
how much the player to move can still collect. [second_check.py](second_check.py) checks the same boards
with separately written code. Both programs run on GitHub after every change.

To take the first player's side against best play:

    python3 verify.py --play cube

## The boards

| Board | Vertices | Total weight | First player | Second player | Shown by |
| --- | :-: | :-: | :-: | :-: | --- |
| cube | 16 | 17 | 8 | 9 | both programs |
| zero-one, with weights 0 and 1 only | 20 | 9 | 4 | 5 | both programs |
| fourteen, with the fewest vertices here | 14 | 21 | 10 | 11 | both programs |
| family, every m >= 4 | 4m | 4m + 1 | at most 2m | at least 2m + 1 | [proof.md](proof.md), and verify.py for m = 4 to 6 |

The first three boards are in [boards.json](boards.json). The family starts with the cube. Take two sides
of m vertices, join every vertex to all but one vertex of the other side so that the missing edges form a
perfect matching, and put a leaf on every vertex. One side gets weight 2, with leaves of weight 1. The
other side gets weight 1, with leaves of weight 0, except that one vertex there gets weight 2. For
m = 4 this is the cube. For m = 4, 5 and 6 the first player gets exactly 2m, as
`python3 verify.py --family 6` shows in about ten seconds.

All weights here are whole numbers. They can also be made positive: both players take the same number of
vertices, so adding 1 to every weight does not change the difference between them. The first player then
gets 16 of 33 on cube, 14 of 29 on zero-one and 17 of 35 on fourteen. `python3 verify.py --positive`
checks this.

## What else falls

An induced subgraph is what remains of a graph when some of its vertices are removed.

- The case of weights 0 and 1, which Hollom [2] lists as open, falls with the board zero-one.
- Conjecture 3.1 of Eoh and Choi [3] (numbering of the arXiv version) is about weights 0 and 1. It says
  that the first player gets at least half on every connected induced subgraph with an even number of
  vertices if and only if no induced subgraph is an odd cycle with a leaf on every vertex. The board
  zero-one is bipartite, so it has no odd cycle at all, and still the first player gets only 4 of 9.
- Conjecture 4.1 of Hollom [2] says that the first player gets at least half on a graph with an even
  number of vertices if no graph of a certain family is an induced subgraph. Every graph of that family
  contains an odd cycle, so every board here is a counterexample. Hollom proposed it after refuting
  Conjecture 3.2 of Eoh and Choi.

## What is not claimed

- That 14 vertices are the fewest possible. Whether there is a counterexample with 12 or fewer vertices
  is open here.
- That 20 vertices are the fewest possible with weights 0 and 1.

## Earlier work

The search that found zero-one uses the reduction for weights 0 and 1 in the proof of Theorem 3.1 of
Hollom [2].

The first player does get at least half on trees [1] and in several other cases [3, 4, 5, 6, 7]. The
board zero-one does not contradict the theorems of Eoh and Choi [3] and of Correia [7]. One of its
induced subgraphs is an even cycle with a leaf on every vertex, which the first of these theorems
excludes. Another is a star with three edges, each divided once by a new vertex, which the second
excludes.

The master's thesis of G. Badiambile (Université de Montréal, October 2026, page 50) still lists the
conjecture as open [8]. So does [MathWorld](https://mathworld.wolfram.com/GraphGrabbingGame.html), in a
page of 21 December 2026. A search of arXiv, DataCite, OpenAlex, GitHub, MathWorld and the Palomar
registry on 22 December 2026 found no earlier counterexample.

1. D. E. Seacrest and T. Seacrest, [Grabbing the gold](https://doi.org/10.1016/j.disc.2012.01.010),
   *Discrete Mathematics* 312 (2012), 1804-1806. Free to read.
2. L. Hollom, [On conjectures concerning the graph grabbing game](https://arxiv.org/abs/2311.02109), 2023.
3. S. Eoh and J. Choi, [The graph grabbing game on {0,1}-weighted
   graphs](https://arxiv.org/abs/1810.03121), *Results in Applied Mathematics* 3 (2019), 100028.
4. S. Boriboon and T. Kittipassorn, [The graph grabbing game on blow-ups of trees and
   cycles](https://arxiv.org/abs/2007.11805), 2020.
5. Y. Egawa, H. Enomoto and N. Matsumoto, [The graph grabbing game on
   K(m,n)-trees](https://doi.org/10.1016/j.disc.2018.02.023), *Discrete Mathematics* 341 (2018), 1555-1560.
6. M. Doki, Y. Egawa and N. Matsumoto, [Graph grabbing game on graphs with forbidden
   subgraphs](https://doi.org/10.7151/dmgt.2440), *Discussiones Mathematicae Graph Theory* 44 (2024).
7. T. Correia, [Two partial results on the Seacrest-Seacrest graph-grabbing
   conjecture](https://github.com/Toolbloxindex/solved-problems/tree/main/results/graph-grabbing-partial-results),
   2026.
8. G. Badiambile, [On a Gray code for spanning forests and a graph grabbing
   game](https://doi.org/10.71781/36414), master's thesis, Université de Montréal, 2026.

## License and citation

Programs: MIT License. Text, proof, picture and data: CC BY 4.0. See [LICENSE](LICENSE) and
[LICENSE-TEXT.md](LICENSE-TEXT.md). To cite this work, use [CITATION.cff](CITATION.cff) or the "Cite this
repository" button on GitHub.
