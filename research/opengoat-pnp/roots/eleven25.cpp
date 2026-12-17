/*
  Cap 25, eleven reds. Exact finite check of the graph inequality.
  C++17, no dependencies. No assertion depends on NDEBUG.
*/
#include <algorithm>
#include <cstdlib>
#include <iostream>

namespace {
constexpr int limit = 12;
int n, low, missing[limit], degree[limit], bits[1 << limit];
long long leaves;
int least;

void check(bool ok) {
    if (!ok) {
        std::cerr << "failed graph check at n=" << n << " low=" << low << '\n';
        std::exit(1);
    }
}

void record() {
    ++leaves;
    int score = 2 * low + 30 * (n - low);
    const int all = (1 << n) - 1;
    int neighbors[limit];
    for (int x = 0; x < n; ++x) {
        neighbors[x] = all ^ (1 << x) ^ missing[x];
        check(bits[neighbors[x]] == (x < low ? 7 : 9));
    }
    for (int x = 0; x < n; ++x) {
        for (int y = x + 1; y < n; ++y) {
            if ((missing[x] & (1 << y)) == 0) continue;
            int common = bits[neighbors[x] & neighbors[y]];
            int deficit = (x < low ? 7 : 9) - common;
            if (y < low) score += -3 + 3 * deficit;
            else if (x < low) score += -14 + deficit;
            else score += -23 + 8 * deficit;
        }
    }
    check(score >= 0);
    least = std::min(least, score);
}

void visit(int x);

// Add exactly r still missing neighbors of x from indices j,...,n-1.
void choose(int x, int j, int r) {
    if (r == 0) {
        visit(x + 1);
        return;
    }
    if (j + r > n) return;
    while (j < n && degree[j] == 0) ++j;
    if (j == n) return;
    // All as-yet unprocessed vertices in this run are interchangeable.
    int end = j + 1;
    while (end < n && (end < low) == (j < low)
           && degree[end] == degree[j] && missing[end] == missing[j]) ++end;
    int last = std::min(end, j + r);
    for (int t = j; t <= last; ++t) {
        // Include a prefix of length t-j.
        if (t > j) {
            --degree[t - 1];
            missing[t - 1] |= 1 << x;
            missing[x] |= 1 << (t - 1);
        }
        choose(x, end, r - (t - j));
    }
    for (int k = j; k < last; ++k) {
        ++degree[k];
        missing[k] ^= 1 << x;
        missing[x] ^= 1 << k;
    }
}

void visit(int x) {
    if (x == n) record();
    else choose(x, x + 1, degree[x]);
}
}

int main() {
    for (int k = 1; k < (1 << limit); ++k) bits[k] = bits[k >> 1] + (k & 1);
    for (n = 8; n <= limit; n += 2) {
        leaves = 0;
        least = 10000;
        for (low = 0; low <= n; ++low) {
            if (low < n && n < 10) continue;
            for (int x = 0; x < n; ++x) {
                check(missing[x] == 0);
                degree[x] = n - 1 - (x < low ? 7 : 9);
            }
            visit(0);
        }
        check(leaves > 0);
        std::cout << "active " << n << " leaves " << leaves
                  << " minimum " << least << '\n';
    }
}
