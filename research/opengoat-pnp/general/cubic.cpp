// Local check for the cubic theorem. Standard C++17, integer arithmetic.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
namespace {
constexpr int n = 8, size = 1 << n;
int weight[size], reflected[size], coeff[size], h[size], p;
int leaves, maximum;

void extend(int s) {
    if (s == size) {
        ++leaves;
        int used = 0;
        for (int u = 1; u < size; ++u)
            if (coeff[u] != 0) used |= u;
        maximum = std::max(maximum, weight[used]);
        if (p >= 4 || maximum > 5 || (p == 0 && maximum > 3) ||
            ((p == 1 || p == 3) && maximum > 4))
            std::exit(1);
        return;
    }

    const int m = weight[s];
    int sum_f = 0, sum_r = 0, odd = 0;
    for (int u = s; u != 0; ) {
        u = (u - 1) & s;
        sum_f += coeff[u];
        sum_r += reflected[u];
    }
    for (int u = s; u; u &= u - 1)
        odd += h[s ^ (u & -u)] % 2;

    for (int x = 0; x <= std::min(m, 6); ++x) {
        if (m == 1 && x != (s < (1 << p))) continue;
        coeff[s] = (1 << x) - sum_f;
        if (m > 3 && coeff[s] != 0) continue;
        const int r = x % 2 ? m - odd : odd;
        for (int y = (x + 3 - 2 * r + 24) % 6; y <= 6; y += 6) {
            reflected[s] = (1 << x) + (1 << y) - sum_r;
            if (m > 2 && reflected[s] != 0) continue;
            h[s] = x;
            extend(s + 1);
        }
    }
}
}
int main() {
    for (int s = 1; s < size; ++s) weight[s] = 1 + weight[s & (s - 1)];
    coeff[0] = 1;
    reflected[0] = 9;
    std::puts("p leaves maximum_relevant");
    for (p = 0; p <= n; ++p) {
        leaves = maximum = 0;
        extend(1);
        std::printf("%d %d %d\n", p, leaves, maximum);
    }
}
