// Second search for counterexamples with weights 0 and 1 to the graph grabbing conjecture.
//
//     c++ -O3 -march=native -std=c++17 search2.cpp -o search2
//     ./search2 K N M
//
// The same search as search1.cpp with the same arguments. The code is separate, but it was written with
// knowledge of the first program and follows the same plan: the cores H are built one vertex at a time, isomorphic
// copies are removed with a canonical form, and a table over all positions gives the value of the game.
// It differs in what it tests: every weighting of the cut vertices of H is solved, also those with an even total,
// so it does not use that the total is odd (Lemma A in zero-one.md). The table is also indexed in another way.
//
// Results go to standard output and the running times to standard error.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <map>
#include <string>
#include <unordered_set>
#include <vector>

typedef uint32_t Bits;
enum { LIMIT = 18, W = 64 };                       // core vertices at most, weightings solved together
typedef std::array<int8_t, W> Row;                 // one number for each of these weightings

struct Core {
    int n;
    std::vector<Bits> adj;
    explicit Core(int n) : n(n), adj(n, 0) {}
    void join(int a, int b) { adj[a] |= Bits(1) << b; adj[b] |= Bits(1) << a; }
    Bits everything() const { return (Bits(1) << n) - 1; }

    bool holds_together(Bits part) const {         // depth-first search inside part; the empty set counts as connected
        if (part == 0) return true;
        std::vector<int> stack(1, __builtin_ctz(part));
        Bits missing = part & (part - 1);
        while (!stack.empty()) {
            Bits found = adj[stack.back()] & missing;
            stack.pop_back();
            missing ^= found;
            for (; found; found &= found - 1) stack.push_back(__builtin_ctz(found));
        }
        return missing == 0;
    }

    Bits removable() const {                       // the vertices that are not cut vertices
        Bits r = 0;
        for (int v = 0; v < n; v++)
            if (holds_together(everything() ^ Bits(1) << v)) r |= Bits(1) << v;
        return r;
    }
};

// Canonical form. A vertex coloring is refined until the colors of the neighbors no longer split a color. As long as
// some color is shared, each of its vertices in turn gets a color of its own and the search goes on. A coloring
// without shared colors is an order of the vertices, and the least adjacency matrix over all such orders is the form.
struct Canonical {
    const Core &g;
    std::string least;
    explicit Canonical(const Core &g) : g(g) { search(std::vector<int>(g.n, 0)); }

    static int distinct(std::vector<int> c) {
        std::sort(c.begin(), c.end());
        return std::unique(c.begin(), c.end()) - c.begin();
    }

    void search(std::vector<int> color) {
        for (int had = distinct(color);;) {
            std::map<std::vector<int>, std::vector<int>> groups;
            for (int v = 0; v < g.n; v++) {
                std::vector<int> sig(1, color[v]);  // the color of v, then those of its neighbors in order
                for (int u = 0; u < g.n; u++)
                    if (g.adj[v] >> u & 1) sig.push_back(color[u]);
                std::sort(sig.begin() + 1, sig.end());
                groups[sig].push_back(v);
            }
            int next = 0;
            for (auto &group : groups) {
                for (int v : group.second) color[v] = next;
                next++;
            }
            if (next == had) break;
            had = next;
        }
        std::vector<std::vector<int>> with(g.n);
        for (int v = 0; v < g.n; v++) with[color[v]].push_back(v);
        for (int c = 0; c < g.n; c++) {
            if (with[c].size() < 2) continue;
            std::vector<Bits> done;
            for (int v : with[c]) {
                // two vertices of one color with the same neighbors can trade places, so one of them will do
                if (std::find(done.begin(), done.end(), g.adj[v]) != done.end()) continue;
                done.push_back(g.adj[v]);
                std::vector<int> split(g.n);
                for (int u = 0; u < g.n; u++) split[u] = 2 * color[u] + (color[u] == c && u != v);
                search(split);
            }
            return;
        }
        std::string form;
        for (int i = 0; i < g.n; i++)
            for (int j = 0; j < i; j++) form.push_back(g.adj[with[i][0]] >> with[j][0] & 1 ? '1' : '0');
        if (least.empty() || form < least) least = form;
    }
};

Core rebuild(const std::string &form, int n) {
    Core g(n);
    size_t at = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < i; j++)
            if (form[at++] == '1') g.join(i, j);
    return g;
}

struct Finding { Core h; Bits leafy, ones; int value; };

// The game on G. A row of the table belongs to the pair (S, C): the core vertices that are left, and those of them that
// still have their leaf. C is packed into as many bits as H has vertices with a leaf. A row holds, for 64
// weightings, the best possible total of the player to move minus that of the other player from there on.
class Game {
    const Core &h;
    Bits leafy;
    int caps;
    std::vector<Bits> packed;
    std::vector<char> fine;                        // is this set of core vertices connected?
    static std::vector<Row> table;                 // used again for the next core, so that it is allocated only once
    Row &row(Bits S, Bits C) { return table[size_t(S) << caps | packed[C]]; }

public:
    Game(const Core &h, Bits leafy) : h(h), leafy(leafy), caps(__builtin_popcount(leafy)), packed(h.everything() + 1), fine(h.everything() + 1) {
        for (Bits s = 0; s <= h.everything(); s++) {
            fine[s] = h.holds_together(s);
            int bit = 0;
            for (int v = 0; v < h.n; v++)
                if (leafy >> v & 1) packed[s] |= (s >> v & 1) << bit++;
        }
        if (table.size() < size_t(1) << (h.n + caps)) table.resize(size_t(1) << (h.n + caps));
    }

    void solve(const std::vector<Bits> &ones, std::vector<Finding> &findings) {
        std::vector<Row> w(h.n, Row{});
        for (int v = 0; v < h.n; v++)
            for (size_t l = 0; l < ones.size(); l++) w[v][l] = ones[l] >> v & 1;
        for (Bits S = 1; S <= h.everything(); S++)
            if (fine[S])
                for (Bits C = 0;; C = (C - (S & leafy)) & (S & leafy)) {
                    position(S, C, w);
                    if (C == (S & leafy)) break;
                }
        const Row &start = row(h.everything(), leafy);
        for (size_t l = 0; l < ones.size(); l++)
            if (start[l] < 0) findings.push_back({h, leafy, ones[l], start[l]});
    }

private:
    void position(Bits S, Bits C, const std::vector<Row> &w) {
        Row &best = row(S, C);
        if ((S & (S - 1)) == 0) {                  // one core vertex v left: the mover gets w(v), whether its leaf is there or not
            best = w[__builtin_ctz(S)];
            return;
        }
        best.fill(-100);
        for (int v = 0; v < h.n; v++) {
            Bits bit = Bits(1) << v;
            if (C & bit) {                         // v has its leaf: only the leaf can go
                const Row &after = row(S, C ^ bit);
                for (int l = 0; l < W; l++) best[l] = std::max<int8_t>(best[l], -after[l]);
            } else if ((S & bit) && fine[S ^ bit]) {
                const Row &after = row(S ^ bit, C);
                for (int l = 0; l < W; l++) best[l] = std::max<int8_t>(best[l], w[v][l] - after[l]);
            }
        }
    }
};
std::vector<Row> Game::table;

int main(int argc, char **argv) {
    if (argc != 4 || std::atoi(argv[2]) > LIMIT) {
        std::cerr << "usage: search2 K N M   (cores with at most K vertices that are not cut vertices and at most N <= " << LIMIT << " vertices, G with at most M)\n";
        return 2;
    }
    const int K = std::atoi(argv[1]), N = std::atoi(argv[2]), M = std::atoi(argv[3]);
    const auto begin = std::chrono::steady_clock::now();
    std::vector<Core> level(1, Core(1));
    std::vector<Finding> findings;
    std::map<int, long> games;                     // number of games by the number of vertices of G
    for (int n = 2; n <= N; n++) {
        std::unordered_set<std::string> forms;
        for (const Core &h : level) {
            Bits black = 1, white = 0;             // the two sides, found from vertex 0 outward
            for (int round = 0; round < h.n; round++)
                for (int v = 0; v < h.n; v++) {
                    if (black >> v & 1) white |= h.adj[v];
                    if (white >> v & 1) black |= h.adj[v];
                }
            for (Bits side : {black, white})
                for (Bits to = side; to; to = (to - 1) & side) {
                    Core g(n);
                    std::copy(h.adj.begin(), h.adj.end(), g.adj.begin());
                    for (int v = 0; v < h.n; v++)
                        if (to >> v & 1) g.join(v, n - 1);
                    if (__builtin_popcount(g.removable()) <= K) forms.insert(Canonical(g).least);
                }
        }
        level.clear();
        std::vector<std::string> sorted(forms.begin(), forms.end());
        std::sort(sorted.begin(), sorted.end());   // the same order on every machine
        for (const std::string &form : sorted) level.push_back(rebuild(form, n));

        long kept = 0, trees = 0, tried = 0;
        std::map<int, long> by_number;             // cores by the number of vertices that are not cut vertices
        for (const Core &h : level) {
            Bits leafy = h.removable(), cut = h.everything() ^ leafy;
            int number = __builtin_popcount(leafy), degrees = 0;
            for (Bits a : h.adj) degrees += __builtin_popcount(a);
            trees += degrees == 2 * (n - 1);
            by_number[number]++;
            if ((n + number) % 2 || n + number > M) continue;
            kept++;
            Game game(h, leafy);
            std::vector<Bits> ones;
            for (Bits s = cut;; s = (s - 1) & cut) {
                ones.push_back(leafy | s);
                if (s == 0 || ones.size() == W) {
                    games[n + number] += ones.size();
                    tried += ones.size();
                    game.solve(ones, findings);
                    ones.clear();
                }
                if (s == 0) break;
            }
        }
        std::cout << "cores on " << n << " vertices: " << level.size() << " (" << trees << " trees), kept " << kept << " with " << tried << " weightings; by vertices that are not cut vertices:";
        for (auto &entry : by_number) std::cout << " " << entry.first << ":" << entry.second;
        std::cout << std::endl;
        std::cerr << n << " vertices done after " << std::fixed << std::setprecision(1) << std::chrono::duration<double>(std::chrono::steady_clock::now() - begin).count() << " s\n";
    }
    long all = 0;
    std::cout << "games by number of vertices of G:";
    for (auto &entry : games) {
        std::cout << " " << entry.first << ":" << entry.second;
        all += entry.second;
    }
    std::cout << "\nK = " << K << ", N = " << N << ", M = " << M << ": " << all << " games, first player below half in " << findings.size() << "\n";
    for (const Finding &f : findings) {
        std::cout << "COUNTEREXAMPLE: G has " << f.h.n + __builtin_popcount(f.leafy) << " vertices, H has " << f.h.n << ". First minus second player: " << f.value << ". Weight 1:";
        for (int v = 0; v < f.h.n; v++)
            if (f.ones >> v & 1) std::cout << " " << v;
        std::cout << ". Leaf at:";
        for (int v = 0; v < f.h.n; v++)
            if (f.leafy >> v & 1) std::cout << " " << v;
        std::cout << ". Edges of H:";
        for (int v = 0; v < f.h.n; v++)
            for (int u = v + 1; u < f.h.n; u++)
                if (f.h.adj[v] >> u & 1) std::cout << " " << v << "-" << u;
        std::cout << "\n";
    }
    return 0;
}
