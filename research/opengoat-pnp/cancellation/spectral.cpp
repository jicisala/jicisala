// Enumerate squared Walsh residue profiles. Standard C++17, no dependencies.
// See spectral.md for the normalization and the completeness argument.
#include <array>
#include <cstdlib>
#include <iostream>
#include <set>
#include <utility>

namespace {
constexpr int max_rank = 9, universe = 1 << max_rank, max_size = 16;
constexpr int max_free = 9; // max(m - (d+1)) among the six requested cases

struct Search {
    const int m, rank, size, inputs;
    std::array<int, universe> weight{}, multiplicity{};
    std::array<bool, universe> used{}, allowed{};
    std::array<int, max_size> point{}, sign_bit{};
    std::set<std::pair<int, int>> profiles;

    explicit Search(int support_size, int dimension)
        : m(support_size), rank(dimension + 1), size(1 << rank), inputs(size / 2) {
        if (rank > max_rank || m > max_size || m <= rank || m-rank > max_free)
            std::abort();
        for (int i = 1; i < universe; ++i)
            weight[i] = 1 + weight[i & (i - 1)];
        for (int i = rank; i < m; ++i) sign_bit[i] = 1 << (i - rank);
    }

    int phase(int mask) const { return weight[mask] % 2 ? -1 : 1; }

    void add(int x, int count) {
        point[count] = x;
        used[x] = true;
        for (int i = 0; i < count; ++i) ++multiplicity[x ^ point[i]];
    }

    void remove(int count) {
        const int x = point[count];
        used[x] = false;
        for (int i = 0; i < count; ++i) --multiplicity[x ^ point[i]];
    }

    void record(int signs) {
        int f[universe / 2];
        for (int y = 0; y < inputs; ++y) {
            int s = 0;
            for (int i = 0; i < m; ++i)
                s += phase(signs & sign_bit[i]) * phase(y & point[i]);
            if (s % 3 == 0) std::abort();
            f[y] = (s % 3 + 3) % 3 == 1 ? 1 : -1;
        }
        int small = 0, negative = 0;
        const int denominator = inputs * inputs % 9;
        for (int i = 0; i < m; ++i) {
            int c = 0;
            for (int y = 0; y < inputs; ++y)
                c += f[y] * phase(y & point[i]);
            int residue = c * c % 9;
            if (residue == denominator) ++small;
            else if (residue == 7 * denominator % 9) ++negative;
            else if (residue != 4 * denominator % 9) std::abort();
        }
        profiles.emplace(small, negative);
    }

    void test_signs() {
        int masks[universe][max_size / 2], length[universe] = {};
        int active[max_size * (max_size - 1) / 2], nactive = 0;
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < i; ++j) {
                int y = point[i] ^ point[j];
                if (length[y] == 0) active[nactive++] = y;
                masks[y][length[y]++] = sign_bit[i] ^ sign_bit[j];
            }
        }
        for (int g = 0; g < (1 << (m-rank)); ++g) {
            bool good = true;
            for (int i = 0; i < nactive; ++i) {
                int y = active[i], s = 0;
                for (int j = 0; j < length[y]; ++j) s += phase(g & masks[y][j]);
                if (s % 3 != 0) {
                    good = false;
                    break;
                }
            }
            if (good) record(g);
        }
    }

    void extend(int count) {
        int left = m-count, required = 0, difference = 0, basis_edges = 0;
        int new_pairs = left * count + left * (left-1) / 2;
        int edge_capacity = left * (3 + count-rank) + left * (left-1) / 2;
        for (int y = 1; y < size; ++y) {
            if (multiplicity[y] != 1) continue;
            if (++required > new_pairs) return;
            if (weight[y] == 2 && ++basis_edges > edge_capacity) return;
            difference = y;
        }
        if (left == 0) {
            test_signs();
            return;
        }
        if (required == 0) {
            for (int x = 1; x < size; ++x) if (allowed[x] && !used[x]) {
                add(x, count);
                extend(count + 1);
                remove(count);
            }
            return;
        }
        for (int i = 0; i < count; ++i) {
            int x = point[i] ^ difference;
            if (used[x] || !allowed[x]) continue;
            add(x, count);
            extend(count + 1);
            remove(count);
        }
        if (left == 1) return;
        for (int x = 1; x < size; ++x) {
            int z = x ^ difference;
            if (x >= z || !allowed[x] || !allowed[z] || used[x] || used[z]) continue;
            add(x, count);
            add(z, count + 1);
            extend(count + 2);
            remove(count + 1);
            remove(count);
        }
    }

    void run() {
        for (int i = 0; i < rank; ++i) add(1 << i, i);
        for (int w = 3; w <= rank; w += 2) {
            for (int x = 1; x < size; ++x)
                allowed[x] = weight[x] % 2 == 1 && weight[x] >= w;
            add((1 << w)-1, rank);
            extend(rank + 1);
            remove(rank);
        }
        std::cout << "m=" << m << " d=" << rank-1 << " profiles";
        if (profiles.empty()) std::cout << " none";
        for (auto [small, negative] : profiles)
            std::cout << " (" << small << "," << negative << ")";
        std::cout << std::endl;
    }
};
} // namespace

int main() {
    for (int d = 4; d <= 6; ++d) Search(13, d).run();
    for (int d = 6; d <= 8; ++d) Search(16, d).run();
}
