// Classification of the two-red cubics. C++20, standard library only.
#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>

using namespace std;
using Row = vector<int>;
constexpr int limit = 9;
constexpr int N = 1 << limit;
int size_of(int x) { return popcount(unsigned(x)); }
void require(bool ok) {
    if (!ok) throw runtime_error("unclassified cubic");
}

Row pairs[N], triples[N], quads[N], tests[N];
int label[N], eta[N], slack[limit];
int last;  // Bit of the vertex being added.
set<Row> children;
long long passed, full, closed;

int residue(int v) { return (v % 3 + 3) % 3; }

bool test(int y) {
    int sum = 0, count = 0;
    for (int t : triples[y]) {
        sum += label[t];
        count += (label[t] != 0);
    }
    sum %= 7;
    if (sum != 0 && sum != 1 && sum != 2 && sum != 4) return false;
    int z = residue(count - (sum != 0));
    if (size_of(y) == 4) {
        eta[y] = z;
        return true;
    }
    for (int q : quads[y]) z -= eta[q];
    return residue(z) == 0;
}

Row relabel(int n, int all) {
    vector<array<int, 3>> degree(n);
    for (int t : triples[all]) if (label[t])
        for (int i = 0; i < n; ++i) if ((t >> i) & 1)
            ++degree[i][label[t] / 2]; // 1,2,4 map to 0,1,2
    Row order(n);
    iota(order.begin(), order.end(), 0);
    stable_sort(order.begin(), order.end(), [&](int i, int j) {
        return degree[i] < degree[j];
    });
    Row result;
    for (int t : triples[all]) {
        int u = 0;
        for (int i = 0; i < n; ++i) if ((t >> i) & 1) u |= 1 << order[i];
        result.push_back(label[u]);
    }
    return result;
}

void inspect(int n) {
    const int all = 2 * last - 1;
    ++passed;
    if (!children.insert(relabel(n, all)).second) return;
    int count = 0, total = 0, covered = 0, weight[limit]{};
    for (int t : triples[all]) if (label[t]) {
        ++count;
        covered |= t;
        total += label[t];
        for (int i = 0; i < n; ++i) if ((t >> i) & 1) weight[i] += label[t];
    }
    if (covered != all) return;
    ++full;
    require(n <= 6);
    if (count % 3 || total % 7) return;
    for (int i = 0; i < n; ++i) if (weight[i] % 7) return;
    ++closed;

    int ones = 0, twos = 0;
    for (int q : quads[all]) {
        ones += (eta[q] == 1);
        twos += (eta[q] == 2);
    }
    if (!ones && !twos) {
        if (n == 5 && count == 6) {
            // All six triples contain one common vertex.
            int common = all;
            for (int t : triples[all]) if (label[t]) common &= t;
            require(size_of(common) == 1);
        } else {
            require(n == 6 && count == 18);
            int missing = 0;
            for (int t : triples[all]) if (!label[t]) missing |= t;
            require(missing == all);
        }
    } else if (!twos && (ones == 3 || ones == 6)) {
        // Split the eta=1 quartets between two single-red families.
        Row single;
        for (int q : quads[all]) if (eta[q] == 1) single.push_back(q);
        for (int split = 1; split < (1 << ones) - 1; ++split) {
            if (size_of(split) % 3) continue;
            bool allowed = true;
            for (int y = 0; y <= all; ++y) {
                int a = 0, b = 0;
                for (int j = 0; j < ones; ++j)
                    if ((single[j] & y) == single[j])
                        ((split >> j) & 1 ? a : b)++;
                if (a % 3 == 2 || b % 3 == 2) allowed = false;
            }
            require(!allowed);
        }
    } else {
        require(ones == 0 && twos == 9);
    }
}

void extend(int n, int index) {
    const auto& links = pairs[last - 1];
    if (index == int(links.size())) {
        inspect(n);
        return;
    }
    int e = links[index];
    for (int x : {0, 1, 2, 4}) {
        label[last | e] = x;
        bool ok = true;
        if (x) for (int i = 0; i < n - 1; ++i)
            if (!((e >> i) & 1) && --slack[i] < 0) ok = false;
        if (ok) for (int y : tests[e]) {
            if (!test(last | y)) {
                ok = false;
                break;
            }
        }
        if (ok) extend(n, index + 1);
        if (x) for (int i = 0; i < n - 1; ++i)
            if (!((e >> i) & 1)) ++slack[i];
    }
}

set<Row> weighted_triples(int end_n) {
    for (int y = 0; y < N; ++y) for (int t = 0; t <= y; ++t)
        if ((t & y) == t) {
            if (size_of(t) == 2) pairs[y].push_back(t);
            if (size_of(t) == 3) triples[y].push_back(t);
            if (size_of(t) == 4) quads[y].push_back(t);
        }
    set<Row> parents{{1}};
    cout << "vertices passed stored covered closed\n";
    for (int n = 4; n <= end_n; ++n) {
        last = 1 << (n - 1);
        for (int y = 0; y < last; ++y) tests[y].clear();
        for (int y = 0; y < last; ++y) if (size_of(y) >= 3)
            tests[pairs[y].back()].push_back(y);
        passed = full = closed = 0;
        children.clear();
        for (const Row& row : parents) {
            fill_n(slack, n, 0);
            int j = 0;
            for (int t : triples[last - 1]) {
                label[t] = row[j++];
                if (label[t]) for (int i = 0; i < n - 1; ++i)
                    if ((t >> i) & 1) ++slack[i];
            }
            for (int q : quads[last - 1]) require(test(q));
            extend(n, 0);
        }
        cout << n << ' ' << passed << ' ' << children.size() << ' '
             << full << ' ' << closed << '\n';
        parents.swap(children);
    }
    return parents;
}

#ifndef QUINTIC_LIBRARY
int main() {
    weighted_triples(limit);
}
#endif
