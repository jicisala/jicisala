// Exact verification for complementary degree caps on the eight-dimensional cube.
// Standard C++17. See README.md for the proof of the pruning rules.
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>

namespace {
constexpr int n = 8, size = 1 << n, half = size / 2;
using Table = std::array<int, size>;

struct Candidate {
    int x, y;                // h(S), h(complement of S)
    int reflected_f, reflected_g;
};

struct Search {
    const int a, b;
    const bool defer_middle;
    int p = 0;
    Table weight{}, exponent{}, reflected_f{}, reflected_g{}, original_f{}, original_g{};
    std::array<std::vector<Candidate>, n + 1> choices;
    std::array<unsigned long long, half + 1> visits{};

    explicit Search(int cap) : a(cap), b(n - a), defer_middle(a == b && a % 2 == 0) {
        for (int s = 1; s < size; ++s)
            weight[s] = 1 + weight[s & (s - 1)];
        for (int m = 0; m <= n; ++m) {
            for (int x = 0; x <= m; ++x) {
                for (int y = 0; y <= n - m; ++y) {
                    if ((x + y + a) % 2 != 0) continue;
                    choices[m].push_back({
                        x, y,
                        (1 << x) - (a % 2 ? -1 : 1) * (1 << y),
                        (1 << (m - x)) - (b % 2 ? -1 : 1) * (1 << (n - m - y))
                    });
                }
            }
        }
    }

    void verify_leaf() const {
        for (int u = 0; u < size; ++u) {
            const int standard = weight[u & ((1 << a) - 1)];
            const bool good = exponent[u] == -1
                ? defer_middle && weight[u] == a && 2 * standard == a
                : exponent[u] == standard;
            if (p != a || !good) {
                std::cerr << "Unexpected survivor at a=" << a << " p=" << p
                          << " mask=" << u << '\n';
                std::exit(2);
            }
        }
    }

    void visit(int s) {
        ++visits[s];
        if (s == half) {
            verify_leaf();
            return;
        }
        const int m = weight[s], other = s ^ (size - 1);
        // Coefficients on proper subsets have already been computed.
        int rf = 0, rg = 0, f = 0, g = 0;
        for (int u = s; u != 0; ) {
            u = (u - 1) & s;
            rf += reflected_f[u];
            rg += reflected_g[u];
            f += original_f[u];
            g += original_g[u];
        }
        int odd_neighbors = 0;
        bool complete = true;
        for (int u = s; u != 0; u &= u - 1) {
            const int z = exponent[s ^ (u & -u)];
            if (z < 0) complete = false;
            else odd_neighbors += z % 2;
        }
        for (const Candidate& c : choices[m]) {
            if (m >= a && c.reflected_f != rf) continue;
            if (m >= b && c.reflected_g != rg) continue;
            if (m == 1 && c.x != (s < (1 << p))) continue;
            if (m == n - 1 && c.y != (p == n)) continue;
            const int r = (c.x % 2) ? m - odd_neighbors : odd_neighbors;
            if (complete && (c.x + a - 2 * r - c.y) % 6 != 0) continue;

            if (!defer_middle) {
                original_f[s] = (1 << c.x) - f;
                original_g[s] = (1 << (m - c.x)) - g;
                if (m > a && original_f[s] != 0) continue;
                if (m > b && original_g[s] != 0) continue;
            }
            reflected_f[s] = c.reflected_f - rf;
            reflected_g[s] = c.reflected_g - rg;
            if (defer_middle && m == a && c.reflected_f == 0) {
                // All surviving choices have x = y and both reflections zero.
                // Defer them as one branch and omit tests depending on their values.
                exponent[s] = exponent[other] = -1;
                visit(s + 1);
                break;
            }
            exponent[s] = c.x;
            exponent[other] = c.y;
            visit(s + 1);
        }
    }

    void run() {
        for (p = a % 3; p <= n; p += 3) {
            if (a == b && 2 * p > n) break;
            visits.fill(0);
            visit(0);
            std::cout << a << ' ' << b << ' ' << p;
            for (int i = 1; i <= half; i *= 2)
                std::cout << ' ' << visits[i];
            std::cout << '\n';
            if (visits[half] != static_cast<unsigned>(p == a)) {
                std::cerr << "Unexpected leaf count\n";
                std::exit(3);
            }
        }
    }
};
} // namespace

int main() {
    std::cout << "a b p v1 v2 v4 v8 v16 v32 v64 v128\n";
    for (int a = 1; a <= n / 2; ++a)
        Search(a).run();
    std::cout << "All leaves verified.\n";
}
