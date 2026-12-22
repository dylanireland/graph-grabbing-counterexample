// First search for counterexamples with weights 0 and 1 to the graph grabbing conjecture.
//
//     c++ -O3 -march=native -std=c++17 search1.cpp -o search1
//     ./search1 K N M
//
// By Lemma A in zero-one.md a smallest counterexample G with weights 0 and 1 is built like this. Take a connected
// bipartite graph H, the core. Give weight 1 to every vertex of H that is not a cut vertex of H and attach one leaf
// of weight 0 to it. Give each cut vertex of H weight 0 or 1, so that the total is odd.
//
// The program builds every connected bipartite graph H on 2 to N vertices of which at most K are not cut
// vertices, one from each class of isomorphic graphs. It keeps those for which G has an even number of
// vertices, at most M, and solves the game on G for every choice of the weights of the cut vertices with an odd
// total. (If H has no cut vertex, there is only one choice, and its total may be even.) It prints every case in which
// the first player gets less than half.
//
// Leaving out every graph with more than K vertices that are not cut vertices loses nothing: removing a vertex
// that is not a cut vertex never makes their number larger (Lemma B in zero-one.md).
//
// Results go to standard output and the running times to standard error. search2.cpp does the same search with
// separately written code and also tries the even totals.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <string>
#include <unordered_set>
#include <vector>

using Set = unsigned;                    // a set of vertices, one bit for each
const int MAXN = 18;                     // most vertices of a core
const int LANES = 32;                    // weightings that are solved at the same time

struct Graph { int n; Set near[MAXN]; }; // near[v] is the set of neighbors of v

int first(Set s) { return __builtin_ctz(s); }
int size(Set s) { return __builtin_popcount(s); }

bool connected(const Graph &g, Set s) {  // is s empty or connected?
    Set reached = s & -s, fresh = reached;
    while (fresh) {
        Set next = 0;
        for (Set q = fresh; q; q &= q - 1) next |= g.near[first(q)];
        fresh = next & s & ~reached;
        reached |= fresh;
    }
    return reached == s;
}

Set not_cut(const Graph &g) {            // the vertices that are not cut vertices
    Set all = (1u << g.n) - 1, result = 0;
    for (int v = 0; v < g.n; v++)
        if (connected(g, all & ~(1u << v))) result |= 1u << v;
    return result;
}

// ---- one graph from each class of isomorphic graphs
//
// refine() colors the vertices so that two vertices of the same color have the same number of neighbors of each
// color. canonical() then tries every vertex of the first color that occurs more than once as the one to single
// out, until all colors are different, and returns the smallest adjacency matrix that arises. Isomorphic graphs
// get the same matrix. Two vertices of one color with the same neighbors can be swapped, so one of them is enough.

using Colors = std::array<int, MAXN>;

void refine(const Graph &g, Colors &color) {
    int before = 0;
    for (int v = 0; v < g.n; v++) before = std::max(before, color[v] + 1);
    while (true) {
        std::vector<std::pair<std::vector<int>, int>> look(g.n);
        for (int v = 0; v < g.n; v++) {
            std::vector<int> around;
            for (Set q = g.near[v]; q; q &= q - 1) around.push_back(color[first(q)]);
            std::sort(around.begin(), around.end());
            around.insert(around.begin(), color[v]);
            look[v] = {around, v};
        }
        std::sort(look.begin(), look.end());
        int c = 0;
        for (int i = 0; i < g.n; i++) {
            if (i && look[i].first != look[i - 1].first) c++;
            color[look[i].second] = c;
        }
        if (c + 1 == before) return;
        before = c + 1;
    }
}

void branch(const Graph &g, Colors color, std::string &best) {
    refine(g, color);
    int count[MAXN] = {0}, chosen = -1;
    for (int v = 0; v < g.n; v++) count[color[v]]++;
    for (int c = 0; c < g.n && chosen < 0; c++)
        if (count[c] > 1) chosen = c;
    if (chosen < 0) {                    // all colors are different: they number the vertices
        int at[MAXN];
        for (int v = 0; v < g.n; v++) at[color[v]] = v;
        std::string matrix;
        for (int i = 0; i < g.n; i++) {
            Set row = 0;
            for (Set q = g.near[at[i]]; q; q &= q - 1) row |= 1u << color[first(q)];
            for (int byte = 0; byte < 3; byte++) matrix += (char)(row >> 8 * byte & 255);
        }
        if (best.empty() || matrix < best) best = matrix;
        return;
    }
    std::vector<Set> tried;
    for (int v = 0; v < g.n; v++) {
        if (color[v] != chosen || std::count(tried.begin(), tried.end(), g.near[v])) continue;
        tried.push_back(g.near[v]);
        Colors next = color;
        for (int u = 0; u < g.n; u++)
            if (color[u] > chosen || (color[u] == chosen && u != v)) next[u]++;
        branch(g, next, best);
    }
}

std::string canonical(const Graph &g) {
    std::string best;
    branch(g, Colors{}, best);
    return best;
}

Graph from_matrix(const std::string &matrix) {
    Graph g{};
    g.n = matrix.size() / 3;
    for (int i = 0; i < 3 * g.n; i++) g.near[i / 3] |= (Set)(unsigned char)matrix[i] << 8 * (i % 3);
    return g;
}

// All graphs with one more vertex: the new vertex is joined to some vertices of one side.
std::vector<Graph> grow(const std::vector<Graph> &old, int K) {
    std::unordered_set<std::string> seen;
    for (const Graph &h : old) {
        Set side[2] = {1, 0}, all = (1u << h.n) - 1;
        while ((side[0] | side[1]) != all)
            for (int v = 0; v < h.n; v++)
                for (int s = 0; s < 2; s++)
                    if (side[s] >> v & 1) side[1 - s] |= h.near[v];
        for (int s = 0; s < 2; s++)
            for (Set joined = side[s]; joined; joined = (joined - 1) & side[s]) {
                Graph g = h;
                g.near[g.n] = joined;
                for (Set q = joined; q; q &= q - 1) g.near[first(q)] |= 1u << g.n;
                g.n++;
                if (size(not_cut(g)) <= K) seen.insert(canonical(g));
            }
    }
    std::vector<std::string> sorted(seen.begin(), seen.end());
    std::sort(sorted.begin(), sorted.end());
    std::vector<Graph> result;
    for (const std::string &matrix : sorted) result.push_back(from_matrix(matrix));
    return result;
}

// ---- the game on G
//
// A position is a connected set S of core vertices that are left and the set C of those vertices of S that still
// have their leaf. value(S, C) is what the player to move gets from here on minus what the other player gets,
// with best play. Its place in the table is place(S) + place(C): a core vertex with a leaf in G counts 0 (gone),
// 1 (left, without its leaf) or 2 (left, with its leaf) times its own unit, any other core vertex 0 or 1 times.

using Values = std::array<signed char, LANES>;

long solve(const Graph &h, Set leafy, const std::vector<Set> &weightings) {
    static std::vector<Values> table;
    static std::vector<long> place;
    static std::vector<char> whole;
    static std::vector<Set> free;        // core vertices whose removal leaves the core connected
    Set all = (1u << h.n) - 1;
    long unit = 1;
    place.assign(all + 1, 0);
    for (int v = 0; v < h.n; v++) {
        for (Set s = 1u << v; s < 2u << v; s++) place[s] = place[s ^ 1u << v] + unit;
        unit *= leafy >> v & 1 ? 3 : 2;
    }
    table.assign(unit, Values{});
    whole.assign(all + 1, 0);
    free.assign(all + 1, 0);
    for (Set s = 0; s <= all; s++) whole[s] = connected(h, s);
    for (Set s = 1; s <= all; s++)
        for (Set q = whole[s] ? s : 0; q; q &= q - 1)
            if (whole[s & ~(q & -q)]) free[s] |= q & -q;

    long wins = 0;
    for (size_t start = 0; start < weightings.size(); start += LANES) {
        int lanes = std::min<size_t>(LANES, weightings.size() - start);
        std::vector<Values> weight(h.n, Values{});
        for (int v = 0; v < h.n; v++)
            for (int l = 0; l < lanes; l++) weight[v][l] = weightings[start + l] >> v & 1;
        for (Set S = 1; S <= all; S++) {
            if (!whole[S]) continue;
            Set caps = S & leafy, C = 0;
            while (true) {               // C runs through the subsets of caps, the smaller ones first
                Values best;
                best.fill(-100);
                for (Set q = C; q; q &= q - 1) {                        // take the leaf of a core vertex
                    const Values &next = table[place[S] + place[C & ~(q & -q)]];
                    for (int l = 0; l < LANES; l++) best[l] = std::max<signed char>(best[l], -next[l]);
                }
                for (Set q = free[S] & ~C; q; q &= q - 1) {             // take a core vertex without a leaf
                    const Values &next = table[place[S & ~(q & -q)] + place[C]], &w = weight[first(q)];
                    for (int l = 0; l < LANES; l++) best[l] = std::max<signed char>(best[l], w[l] - next[l]);
                }
                if (C && size(S) == 1)                                  // the last core vertex may go before its leaf
                    for (int l = 0; l < LANES; l++) best[l] = std::max(best[l], weight[first(S)][l]);
                table[place[S] + place[C]] = best;
                if (C == caps) break;
                C = (C - caps) & caps;
            }
        }
        const Values &result = table[place[all] + place[leafy]];
        for (int l = 0; l < lanes; l++) {
            if (result[l] >= 0) continue;
            wins++;
            printf("COUNTEREXAMPLE: G has %d vertices, H has %d. First minus second player: %d. Weight 1:", h.n + size(leafy), h.n, result[l]);
            for (int v = 0; v < h.n; v++)
                if (weightings[start + l] >> v & 1) printf(" %d", v);
            printf(". Leaf at:");
            for (int v = 0; v < h.n; v++)
                if (leafy >> v & 1) printf(" %d", v);
            printf(". Edges of H:");
            for (int v = 0; v < h.n; v++)
                for (Set q = h.near[v] >> v << v; q; q &= q - 1) printf(" %d-%d", v, first(q));
            printf("\n");
        }
    }
    return wins;
}

int main(int argc, char **argv) {
    if (argc != 4 || atoi(argv[2]) > MAXN) {
        fprintf(stderr, "usage: search1 K N M   (cores with at most K vertices that are not cut vertices and at most N <= %d vertices, G with at most M)\n", MAXN);
        return 2;
    }
    int K = atoi(argv[1]), N = atoi(argv[2]), M = atoi(argv[3]);
    clock_t begin = clock();
    std::vector<Graph> cores(1, Graph{1, {0}});
    long games = 0, wins = 0;
    for (int n = 2; n <= N; n++) {
        cores = grow(cores, K);
        long kept = 0, now = 0;
        for (const Graph &h : cores) {
            Set all = (1u << n) - 1, leafy = not_cut(h), cut = all & ~leafy;
            if ((n + size(leafy)) % 2 || n + size(leafy) > M) continue;
            kept++;
            std::vector<Set> weightings;
            for (Set ones = cut;; ones = (ones - 1) & cut) {
                if (size(leafy | ones) % 2) weightings.push_back(leafy | ones);
                if (!ones) break;
            }
            if (weightings.empty()) continue;           // no cut vertex and an even total
            now += weightings.size();
            wins += solve(h, leafy, weightings);
        }
        games += now;
        printf("cores on %d vertices: %zu, kept %ld with %ld weightings\n", n, cores.size(), kept, now);
        fprintf(stderr, "%d vertices done after %.1f s\n", n, (clock() - begin) / (double)CLOCKS_PER_SEC);
        fflush(stdout);
    }
    printf("K = %d, N = %d, M = %d: %ld games, first player below half in %ld\n", K, N, M, games, wins);
    return 0;
}
