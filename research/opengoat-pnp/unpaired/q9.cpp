// Exhaustive check of nine essential bits modulo 7.
// Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
// See q9.md for the reduction, symmetries and output columns.
// Use C++17, 32-bit or wider int. With no arguments this uses one worker.
#include <algorithm>
#include <atomic>
#include <climits>
#include <thread>

#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;
// One representative exponent, four Moebius coefficients and the raw
// reflected difference. A block runs over all subsets of the first triple.
struct Cell {
    int h, f, g, r, t, R;
};
struct Block {
    Cell a[8];
};
struct Pair {
    int v;
};
using Count = unsigned long long;
struct Search {
    // major is the majority class size. color is its singleton exponent.
    int major, color, rank0;
    int w[512]{}, lo[512]{}, odd[256]{}, subset[256][256]{}, masks[256]{};
    Cell c[256]{};
    int fast[4][4][63]{}, allowed[10][10][63]{}, inv[63]{}, mate[10][10][6]{};
    vector<Block> V, E;
    vector<int> head;
    vector<vector<Pair>> out;
    int nv, first, stop;
    Count counts[12]{}, tested[12]{};
    // Code of a majority triple after sorting its three edge labels.
    int rank(int x, int y, int z, int h) {
        int a = min(x, min(y, z)), b = max(x, max(y, z));
        int code = 4 * (9 * a + 3 * (x + y + z - a - b) + b) + h;
        return code == (color ? 107 : 0) ? 108 : code;
    }
    Search(int maj, int end) : major(maj), color(maj == 7), stop(end) {
        fill(inv, inv + 63, -1);
        for (int x = 0; x < 6; x++) {
            inv[1ull << x] = x;
        }
        for (int i = 1; i < 512; i++) {
            w[i] = w[i >> 1] + (i & 1);
            lo[i] = i & -i;
        }
        for (int s = 1; s < 256; s++)
            for (int v = s; v;) {
                v = (v - 1) & s;
                subset[s][masks[s]++] = v;
            }
        for (int m = 0; m <= 8; m++)
            for (int o = 0; o <= m; o++)
                for (int x = 0; x <= min(5, m); x++) {
                    int y = (x + 4 - 2 * ((x & 1) ? m - o : o) + 18) % 6;
                    mate[m][o][x] = y;
                    if (y % 3 <= 9 - m)
                        allowed[m][o][((1 << x) - (1 << y) + 63) % 63] |= 1 << x;
                }
        for (int o = 0; o < 4; o++)
            for (int p = 0; p < 4; p++)
                for (int C = 0; C < 63; C++)
                    for (int x = 0; x < 4; x++) {
                        int R = (1 << x) - (1 << mate[3][o][x]);
                        if (allowed[4][p + (x & 1)][(C + R + 63) % 63])
                            fast[o][p][C] |= 1 << x;
                    }
    }
    // Predict R on the three four-sets adjoining one anchor bit to a,b,d.
    int prefilter(int a, int b, int d) {
        int u = a + b, v = a + d, t = b + d;
        int o = (c[u].h & 1) + (c[v].h & 1) + (c[t].h & 1), opt = 15;
        for (int i = 1; i <= 4 && opt; i *= 2) {
            int p = (c[u + i].h & 1) + (c[v + i].h & 1) + (c[t + i].h & 1);
            int C = c[i].R - c[0].R - (c[a + i].R - c[a].R) - (c[b + i].R - c[b].R) -
                    (c[d + i].R - c[d].R) + c[u + i].R - c[u].R + c[v + i].R - c[v].R +
                    c[t + i].R - c[t].R;
            opt &= fast[o][p][(C + 630) % 63];
        }
        return opt;
    }
    // On entry all strict submasks have been assigned. Return a bitset
    // of possible values of the exponent, plus the four coefficient sums.
    int opt(int s, Cell &z) {
        int m = w[s], o = 0;
        for (int v = s; v; v &= v - 1)
            o += c[s ^ lo[v]].h & 1;
        odd[s] = o;
        z = {};
        for (int j = 0; j < masks[s]; j++) {
            auto &b = c[subset[s][j]];
            z.f += b.f;
            z.g += b.g;
            z.r += b.r;
            z.t += b.t;
        }
        if (m < 4)
            return (2 << m) - 1;
        int u = allowed[m][o][(z.r % 63 + 63) % 63];
        if (m > 4 && u) {
            int x = inv[(z.f % 63 + 63) % 63];
            if (x < 0 || !(u & (1 << x)))
                return 0;
            int y = mate[m][o][x];
            if (((1 << (m - x)) + (1 << ((15 - m - y) % 3)) - z.t) % 7)
                return 0;
            if (m > 5 && ((1 << (m - x)) - z.g) % 7)
                return 0;
            if (m == 8 && y % 3 != 1 - color)
                return 0;
            return 1 << x;
        }
        return u;
    }
    // Install one choice, enforcing the ordering on majority triples.
    bool put(int s, int x, const Cell &z) {
        int m = w[s], y = mate[m][odd[s]][x];
        if (m == 3 && s >= 8 && s < (1 << major) && c[lo[s]].h == color &&
            c[lo[s ^ lo[s]]].h == color &&
            c[lo[(s ^ lo[s]) ^ lo[s ^ lo[s]]]].h == color) {
            int i = s ^ lo[s], j = s ^ lo[i], k = s ^ lo[i ^ lo[i]];
            if (rank(c[i].h, c[j].h, c[k].h, x) < rank0)
                return false;
        }
        int f = 1 << x, g = 1 << (m - x);
        c[s] = {x,
                f - z.f,
                g - z.g,
                f - (1 << y) - z.r,
                g + (1 << ((15 - m - y) % 3)) - z.t,
                f - (1 << y)};
        return true;
    }
    void act(int s, int x) {
        Cell z;
        int u = opt(s, z);
        if (!(u & (1 << x)) || !put(s, x, z))
            abort();
    }
    void save(vector<Block> &dest, int m) {
        Block b;
        for (int s = 0; s < 8; s++)
            b.a[s] = c[m + s];
        dest.push_back(b);
    }
    void load(const Block &b, int m) {
        for (int s = 0; s < 8; s++)
            c[m + s] = b.a[s];
    }
    int idx[8];
    // base=8 creates vertex types, base=24 creates edge decorations.
    void create(int base, int j, int i, int v) {
        if (j == 8) {
            if (base == 8)
                save(V, base);
            else {
                if (E.size() >= INT_MAX)
                    abort();
                int id = (int)E.size();
                save(E, base);
                // Both directions share this list, including loops i == v.
                int key = i * nv + v;
                if (head[key] < 0) {
                    out[i].push_back({v});
                    if (i != v)
                        out[v].push_back({i});
                }
                nextE.push_back(head[key]);
                head[key] = head[v * nv + i] = id;
            }
            return;
        }
        int s = base + j;
        Cell z;
        int u = opt(s, z);
        if (base == 8 && j == 0)
            u = 1 << i;
        for (; u; u &= u - 1) {
            int x = inv[u & -u];
            if (put(s, x, z))
                create(base, j + 1, i, v);
        }
    }
    vector<int> nextE;
    // The face on k bits is ready. Add a vertex adjacent to every earlier
    // vertex outside the anchor, or check the full eight-bit face.
    void leaf(int k) {
        ++counts[k];
        if (k == stop) {
            int mask = (1 << major) - 1;
            if (!color)
                mask ^= 511;
            if (k == 8)
                for (int s = 0; s < 256; s++) {
                    int o = 0;
                    for (int i = s; i; i &= i - 1)
                        o += c[s ^ lo[i]].h & 1;
                    int y = mate[w[s]][o][c[s].h];
                    if (major != 5 || c[s].h % 3 != w[s & mask] % 3 || y % 3 != w[(511 ^ s) & mask] % 3) {
                        printf("BAD %d %d %d %d\n", major, s, c[s].h, y);
                        exit(2);
                    }
                }
            return;
        }
        bool same = k < major;
        int l = same ? idx[k - 1] : ((k == major) ? first : idx[k - 1]),
            hi = same ? first : nv;
        for (auto d : out[idx[3]]) {
            int v = d.v;
            if (v < l || v >= hi)
                continue;
            bool ok = true;
            for (int j = 4; j < k; j++)
                if (head[idx[j] * nv + v] < 0) {
                    ok = false;
                    break;
                }
            if (!ok)
                continue;
            idx[k] = v;
            load(V[v], 1 << k);
            join(k, 3);
        }
    }
    // Choose the edge to j. Complete every mask with the two largest
    // bit indices k,j before selecting the next edge.
    void join(int k, int j) {
        if (j == k) {
            leaf(k + 1);
            return;
        }
        int m = (1 << k) + (1 << j);
        for (int u = head[idx[j] * nv + idx[k]]; u >= 0; u = nextE[u]) {
            load(E[u], m);
            if (j == 3)
                join(k, j + 1);
            else {
                ++tested[j];
                int choices = prefilter(8, 1 << j, 1 << k);
                if (choices)
                    fillblock(k, j, m + 8, m + (1 << j), choices);
            }
        }
    }
    void fillblock(int k, int j, int s, int end, int choices = 63) {
        if (s == end) {
            join(k, j + 1);
            return;
        }
        Cell z;
        int u = opt(s, z) & choices;
        for (; u; u &= u - 1) {
            int x = inv[u & -u];
            if (put(s, x, z))
                fillblock(k, j, s + 1, end);
        }
    }
    void run(int x, int y, int z, int t) {
        rank0 = rank(x, y, z, t);
        act(0, 0);
        act(1, color);
        act(2, color);
        act(3, x);
        act(4, color);
        act(5, y);
        act(6, z);
        act(7, t);
        create(8, 0, color, 0);
        first = (int)V.size();
        if (stop > major)
            create(8, 0, 1 - color, 0);
        nv = (int)V.size();
        if (nv > 17280)
            abort();
        head.assign(nv * nv, -1);
        out.resize(nv);
        for (int i = 0; i < nv; i++) {
            load(V[i], 8);
            for (int j = i; j < nv; j++) {
                load(V[j], 16);
                create(24, 0, i, j);
            }
        }

        for (int i = 0; i < first; i++) {
            load(V[i], 8);
            idx[3] = i;
            leaf(4);
        }
        printf("%d %d %d %d %zu %llu %llu %llu %llu %llu %llu\n", major, rank0, first, nv,
               E.size(), counts[5], tested[4], counts[6], tested[5], counts[7],
               counts[8]);
        fflush(stdout);
    }
};
int main(int argc, char **argv) {
    static_assert(INT_MAX >= 2147483647, "32-bit int required");
    long requested = 1;
    if (argc > 2)
        return 1;
    if (argc == 2) {
        char *end = nullptr;
        requested = strtol(argv[1], &end, 10);
        if (*end || requested < 1 || requested > 120)
            return 1;
    }
    int workers = static_cast<int>(requested);
    printf("major rank types all_types edges v5 trials6 v6 trials7 v7 v8\n");
    atomic<int> cursor{0}, finished{0}, survivors{0};
    auto work = [&]() {
        int current = cursor++, serial = 0;
        for (int g = 0; g < 3; g++) {
            int major = 5 + (g == 0 ? 0 : g + 1);
            for (int x = 0; x <= 2; x++)
                for (int y = x; y <= 2; y++)
                    for (int z = y; z <= 2; z++)
                        for (int t = 0; t < 4; t++) {
                            if (current == serial++) {
                                auto q = new Search(major, 8);
                                q->run(x, y, z, t);
                                survivors += static_cast<int>(q->counts[8]);
                                finished++;
                                delete q;
                                current = cursor++;
                            }
                        }
        }
    };
    vector<thread> pool;
    for (int i = 0; i < workers; i++)
        pool.emplace_back(work);
    for (auto &th : pool)
        th.join();
    if (finished != 120 || survivors < 1)
        return 3;
    printf("Verified 120 cases and %d leaves.\n", (int)survivors);
}
