// Five-bit residual lifting checker. Standard C++17, optional thread count.
// The program needs no input data. All arithmetic in the search is integral.
#include <algorithm>
#include <array>
#include <atomic>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

namespace {
constexpr int N = 32;
using Row = std::array<int,N>;
struct Face {
    Row state{}, f{}, u{}, v{}, g{};
};
struct Entry {
    int state, f, u, v, g;
};
struct Options {
    int n = 0;
    Entry e[6]{};
};

constexpr int weight(int mask) {
    return mask ? 1 + weight(mask & (mask - 1)) : 0;
}
int power(int j) {
    return 1 << ((j % 6 + 6) % 6);
}
int mod7(int value) {
    return (value % 7 + 7) % 7;
}

// First three indices are b, p, and the residual sign-change count for d=0.
// The final index specifies the required residue of u or 7 for unrestricted.
Options choices[6][6][11][8];
std::vector<Row> permutations;
std::array<int,10> pairs{};
int nsub[N], sub[N][N], sign_of[N][N];
void initialize() {
    int index = 0;
    for (int mask = 0; mask < N; ++mask) {
        if (weight(mask) == 2) pairs[index++] = mask;
        for (int j = 0; j < mask; ++j) if ((mask & j) == j) {
            int i = nsub[mask]++;
            sub[mask][i] = j;
            sign_of[mask][i] = weight(mask ^ j) % 2 ? 1 : -1;
        }
    }
    std::array<int,5> perm{1,2,4,8,16};
    do {
        Row map{};
        for (int mask = 0; mask < N; ++mask)
            for (int i = 0; i < 5; ++i)
                if (mask & (1 << i)) map[mask] += perm[i];
        permutations.push_back(map);
    } while (std::next_permutation(perm.begin(), perm.end()));

    for (int b = 0; b <= 5; ++b) for (int p = 0; p <= 5; ++p) {
        int k = b + p;
        for (int before = 0; before <= k; ++before) {
            for (int d = 0; d <= 1; ++d) {
                if (!k && d) continue;
                int flips = d ? k - before : before;
                for (int q = p%2; q <= (k <= 3 ? k : 5); q += 2) {
                    int J = power(q), H = power(q + 5 - 2*flips);
                    int f = J - power(p);
                    int u = f - H + power(5-p);
                    int v = (1-2*d)*(J+H) - power(p) - power(5-p);
                    int g = (1-2*d)*J - power(p);
                    Entry x{2*q+d, f, u, v, g};
                    for (int key : {mod7(u), 7}) {
                        Options& a = choices[b][p][before][key];
                        a.e[a.n++] = x;
                    }
                }
            }
        }
    }
}

// Representatives for the first two levels of an initial row.
// Sort singleton d, then take the lexicographically least pair word
// under the permutations fixing the singleton word.
std::vector<Row> prefixes() {
    std::vector<Row> result;
    for (int zeros = 0; zeros <= 5; ++zeros) {
        Row prefix{};
        for (int i = 0; i < 5; ++i) prefix[1 << i] = 2 + (i >= zeros);
        std::vector<Row> group;
        for (const auto& perm : permutations) {
            bool ok = true;
            for (int i = 1; i < N; i *= 2)
                if (prefix[perm[i]] != prefix[i]) ok = false;
            if (ok) group.push_back(perm);
        }
        for (int code = 0; code < (1 << 20); ++code) {
            for (int i = 0; i < 10; ++i) {
                int t = (code >> (2*i)) & 3;
                prefix[pairs[i]] = 4*(t/2) + t%2;
            }
            bool least = true;
            for (const Row& perm : group) {
                for (int s : pairs) if (prefix[perm[s]] != prefix[s]) {
                    least = prefix[s] < prefix[perm[s]];
                    break;
                }
                if (!least) break;
            }
            if (least) result.push_back(prefix);
        }
    }
    return result;
}

// The forced value at a mask if its coefficient must vanish.
inline int predicted(const Row& row, int mask) {
    int value = 0;
    for (int i = 0; i < nsub[mask]; ++i)
        value += sign_of[mask][i] * row[sub[mask][i]];
    return value;
}

// Constant-mask variant for the most frequent, one-B-bit search.
template<int S, int J=S>
inline int fixed_sum(const Row& r) {
    if constexpr (J == 0) return 0;
    else {
        constexpr int k = (J-1) & S;
        constexpr int sign = weight(S ^ k) % 2 ? 1 : -1;
        return sign*r[k] + fixed_sum<S,k>(r);
    }
}

struct Search {
    int b = 0;
    // base contains alternating sums at proper B-subsets. Its state
    // field counts d=1 among the b immediate B-predecessors.
    Face base{}, current{};
    const Row* prefix = nullptr;
    std::vector<Face> found;
    long long nodes = 0;

    void save() {
        Face f = current;
        for (int s = 0; s < N; ++s) {
            f.f[s] += base.f[s];
            f.u[s] += base.u[s];
            f.v[s] += base.v[s];
            f.g[s] += base.g[s];
        }
        found.push_back(f);
    }

    // On the initial face f has cap 3. In general the caps of f,u,v,g
    // are 4,3,4,5, so a B-coefficient on b bits leaves caps smaller by b.
    void visit(int S) {
        ++nodes;
        if (S == N) { save(); return; }
        int p = weight(S), k = p+b;
        int before = base.state[S];
        for (int i = 1; i < N; i *= 2)
            if (S & i) before += 1 - current.state[S ^ i]%2;
        int key = k >= 4 ? mod7(base.u[S] + predicted(current.u,S)) : 7;
        const auto& list = choices[b][p][before][key];
        if (!list.n) return;
        bool check_f = p >= 4 || k >= 5;
        int F = check_f ? base.f[S] + predicted(current.f,S) : 0;
        int V = k >= 5 ? base.v[S] + predicted(current.v,S) : 0;
        int G = k >= 6 ? base.g[S] + predicted(current.g,S) : 0;
        for (int i = 0; i < list.n; ++i) {
            const auto& x = list.e[i];
            if (b == 0 && p <= 2 && x.state != (*prefix)[S]) continue;
            if (check_f && (x.f - F)%7) continue;
            if (k >= 5 && (x.v - V)%63) continue;
            if (k >= 6 && (x.g - G)%63) continue;
            current.state[S] = x.state;
            current.f[S] = x.f - base.f[S];
            current.u[S] = x.u - base.u[S];
            current.v[S] = x.v - base.v[S];
            current.g[S] = x.g - base.g[S];
            visit(S+1);
        }
    }

    // Same search specialized to b=1.
    template<int S>
    void single() {
        ++nodes;
        if constexpr (S == N) save();
        else {
            constexpr int p = weight(S);
            int before = base.state[S];
            for (int i = 1; i < N; i *= 2)
                if (S & i) before += 1 - current.state[S ^ i]%2;
            int key = p >= 3 ? mod7(base.u[S] + fixed_sum<S>(current.u)) : 7;
            const auto& list = choices[1][p][before][key];
            if (!list.n) return;
            int F = p >= 4 ? base.f[S] + fixed_sum<S>(current.f) : 0;
            int V = p >= 4 ? base.v[S] + fixed_sum<S>(current.v) : 0;
            int G = p >= 5 ? base.g[S] + fixed_sum<S>(current.g) : 0;
            for (int i = 0; i < list.n; ++i) {
                const auto& x = list.e[i];
                if (p >= 4 && ((x.f - F)%7 || (x.v - V)%63)) continue;
                if (p >= 5 && (x.g - G)%63) continue;
                current.state[S] = x.state;
                current.f[S] = x.f - base.f[S];
                current.u[S] = x.u - base.u[S];
                current.v[S] = x.v - base.v[S];
                current.g[S] = x.g - base.g[S];
                single<S+1>();
            }
        }
    }
};

struct Counts {
    long long tests=0, nodes=0, empty=0, survivors=0, multiple=0, nonlinear=0;
    Counts& operator+=(const Counts& v) {
        tests += v.tests; nodes += v.nodes; empty += v.empty;
        survivors += v.survivors; multiple += v.multiple; nonlinear += v.nonlinear;
        return *this;
    }
};
using Counters = std::array<Counts,6>;
using Word = std::vector<int>;

// All previously selected rows are uniquely specified by the multiset
// of their singleton types. Try adjoining one new type, including repeats.
void extensions(const Face& first, Counters& counts) {
    std::map<Word,Face> table;
    table[{}] = first;
    Search one;
    one.b = 1;
    one.base = first;
    for (int s=0; s<N; ++s) one.base.state[s] %= 2;
    one.single<0>();
    ++counts[1].tests;
    counts[1].nodes += one.nodes;
    counts[1].survivors += one.found.size();
    if (one.found.size() > 1) ++counts[1].multiple;
    if (one.found.empty()) throw std::logic_error("No singleton extension");
    int types = 0;
    for (const auto& f : one.found) table[{types++}] = f;
    for (int b=2; b<=5; ++b) {
        auto& c = counts[b];
        std::vector<Word> keys;
        for (const auto& x : table)
            if (int(x.first.size()) == b-1) keys.push_back(x.first);
        for (const auto& prefix : keys) for (int t=prefix.back(); t<types; ++t) {
            Word word=prefix;
            word.push_back(t);
            Search more;
            more.b=b;
            bool valid = true;
            for (int i=0; i<(1<<b)-1; ++i) {
                Word subword;
                for (int j=0; j<b; ++j) if (i & (1<<j)) subword.push_back(word[j]);
                auto it = table.find(subword);
                if (it == table.end()) { valid=false; break; }
                const auto& f = it->second;
                int h = b-weight(i);
                int z = h%2 ? 1 : -1;
                auto& base = more.base;
                for (int s=0; s<N; ++s) {
                    if (h==1) base.state[s] += f.state[s]%2;
                    base.f[s] += z*f.f[s];
                    base.u[s] += z*f.u[s];
                    base.v[s] += z*f.v[s];
                    base.g[s] += z*f.g[s];
                }
            }
            if (!valid) continue;
            ++c.tests;
            more.visit(0);
            c.nodes += more.nodes;
            c.survivors += more.found.size();
            if (more.found.empty()) { ++c.empty; continue; }
            if (more.found.size() > 1)
                throw std::logic_error("Multiple extensions on a higher face");
            const Face& f = more.found.front();
            bool nonlinear = false;
            for (int s=0; s<N; ++s) if ((f.f[s] - more.base.f[s])%7)
                nonlinear = true;
            if (nonlinear) ++c.nonlinear;
            if (b>=3 && nonlinear)
                throw std::logic_error("Cubic or higher coefficient");
            table.emplace(word,f);
        }
    }
}

// For a fixed prefix, keep one full row per orbit of its stabilizer.
void process(const Row& prefix, Counters& counts) {
    std::vector<const Row*> stabilizer;
    for (const Row& p : permutations) {
        bool ok=true;
        for (int i=0; i<N; ++i) if (prefix[p[i]] != prefix[i]) {ok=false;break;}
        if (ok) stabilizer.push_back(&p);
    }
    Search start;
    start.prefix = &prefix;
    start.visit(0);
    ++counts[0].tests;
    counts[0].nodes += start.nodes;
    if (start.found.empty()) ++counts[0].empty;
    for (const Face& f : start.found) {
        bool least = true;
        for (const Row* perm : stabilizer) {
            for (int i=0; i<N; ++i) if (f.state[(*perm)[i]] != f.state[i]) {
                least = f.state[i] < f.state[(*perm)[i]];
                break;
            }
            if (!least) break;
        }
        if (!least) continue;
        ++counts[0].survivors;
        extensions(f,counts);
    }
}
}

int main(int argc, char** argv) {
    initialize();
    auto tasks = prefixes();
    int n = argc > 1 ? std::stoi(argv[1]) : 1;
    if (n < 1) throw std::invalid_argument("Expected positive thread count");
    std::atomic<std::size_t> next{0};
    std::vector<Counters> counts(n);
    std::vector<std::thread> workers;
    for (int j=0; j<n; ++j) workers.emplace_back([&,j]() {
        for (;;) {
            auto index = next++;
            if (index >= tasks.size()) break;
            process(tasks[index],counts[j]);
        }
    });
    for (auto& worker : workers) worker.join();
    std::cout << "b tests nodes empty retained multiple nonlinear\n";
    for (int b=0; b<=5; ++b) {
        Counts c;
        for (const auto& row : counts) c+=row[b];
        std::cout << b << ' ' << c.tests << ' ' << c.nodes << ' ' << c.empty
                  << ' ' << c.survivors << ' ' << c.multiple << ' '
                  << c.nonlinear << '\n';
    }
}
