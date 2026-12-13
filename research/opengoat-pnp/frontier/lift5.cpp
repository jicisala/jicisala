#include <array>
#include <algorithm>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

// Finite lifting tests on a five-bit face. C++17, no external dependencies.
namespace {
constexpr int N = 32;
using Row = std::array<int, N>;
struct Face {
    Row state{};  // 2*q + d at each mask
    Row f{}, g{}, u{}, v{};
};

int weight[N], submask[N][N], sign_of[N][N], count_sub[N];
Face standard;
std::vector<Face> initial;
std::set<Row> seen;
long long nodes[3][6], leaves[3][6];

int power(int q) {
    return 1 << ((q % 6 + 6) % 6);
}

// Value forced at mask when the coefficient there must vanish.
int predicted(const Row& values, int mask) {
    int sum = 0;
    for (int i = 0; i < count_sub[mask]; ++i)
        sum += values[submask[mask][i]] * sign_of[mask][i];
    return sum;
}

struct Search {
    int l, b;
    const Face& base;
    Face current;

    void visit(int S) {
        ++nodes[l][b];
        if (S == N) {
            ++leaves[l][b];
            if (b == 0) {
                initial.push_back(current);
                if (l == 2 && current.state != standard.state)
                    throw std::logic_error("Nonstandard two-pair initial row");
            } else if (current.state != base.state) {
                throw std::logic_error("Nonconstant extension");
            }
            return;
        }

        int p = weight[S], k = p + b;
        // Sign-changing residual deletions if d=0 at this vertex.
        int before = b * (base.state[S] & 1);
        for (int i = 1; i < N; i *= 2)
            if (i & S) before += 1 - (current.state[S ^ i] & 1);

        int max_q = k + l <= 4 ? k : 5;
        int modulus = l == 1 ? 63 : 7;
        int F = 0, G = 0, U = 0, V = 0;
        if (k > 5-l) F = predicted(current.f, S);
        if (k > 6-l) G = predicted(current.g, S);
        if (k > 4-l) U = predicted(current.u, S);
        if (k > 5-l) V = predicted(current.v, S);
        for (int d = 0; d <= 1; ++d) {
            int flips = d ? k - before : before;
            for (int q = (p + (l-1)*d) % 2; q <= max_q; q += 2) {
                if (l == 1 && b == 0 && p <= 2 && (d || q != p)) continue;
                int a = power(q), h = power(q + 5 - 2*flips);
                int f = a - power(p);
                int g = l == 1 ? (1-2*d)*a - power(p) : d*a;
                int u = l == 1 ? f - h + power(5-p) : f + h - power(5-p);
                int v = l == 1 ? (1-2*d)*(a+h) - power(p) - power(5-p)
                               : d*(a-h);

                // For b>0 subtract the common row at proper B-subsets.
                if (k > 4-l && (u - base.u[S] - U) % 7) continue;
                if (k > 5-l && (v - base.v[S] - V) % modulus) continue;
                if (k > 5-l && (f - base.f[S] - F) % 7) continue;
                if (k > 6-l && (g - base.g[S] - G) % modulus) continue;
                current.state[S] = 2*q + d;
                current.f[S] = f - base.f[S];
                current.g[S] = g - base.g[S];
                current.u[S] = u - base.u[S];
                current.v[S] = v - base.v[S];
                visit(S + 1);
            }
        }
    }
};

// Is this the first row encountered in its orbit under all A-bit permutations?
bool fresh(const Face& f) {
    if (seen.count(f.state)) return false;
    std::array<int,5> perm{1, 2, 4, 8, 16};
    do {
        Row row{};
        for (int i = 0; i < N; ++i) {
            int p = 0;
            for (int j = 0; j < 5; ++j)
                if (i & (1 << j)) p += perm[j];
            row[i] = f.state[p];
        }
        seen.insert(row);
    } while (std::next_permutation(perm.begin(), perm.end()));
    return true;
}
}

int main() {
    for (int i = 0; i < N; ++i) {
        for (int b = 1; b < N; b *= 2)
            if (i & b) ++weight[i];
        standard.state[i] = 2 * weight[i];
        for (int j = 0; j < i; ++j) if ((i & j) == j) {
            submask[i][count_sub[i]] = j;
            sign_of[i][count_sub[i]++] = (weight[i] - weight[j]) % 2 ? 1 : -1;
        }
    }
    for (int l : {1, 2}) {
        initial.clear();
        seen.clear();
        Search{l, 0, standard, {}}.visit(0);
        int orbits = 0;
        for (const Face& f : initial) if (fresh(f)) {
            ++orbits;
            for (int b = 1; b <= 6-l; ++b) {
                auto count = leaves[l][b];
                Search{l, b, f, {}}.visit(0);
                if (leaves[l][b] != count+1)
                    throw std::logic_error("Expected one extension");
            }
        }
        if (!seen.count(standard.state) || seen.size() != initial.size())
            throw std::logic_error("Initial orbit mismatch");
        std::cout << "l=" << l << " orbits=" << orbits << '\n';
        std::cout << "b  nodes  leaves\n";
        for (int b = 0; b <= 6-l; ++b)
            std::cout << b << ' ' << nodes[l][b] << ' ' << leaves[l][b] << '\n';
    }
}
