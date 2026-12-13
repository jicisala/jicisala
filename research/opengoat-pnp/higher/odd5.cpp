// Verify the five-red criterion using only red faces of dimension five.
// C++17, standard library, no arguments or input files.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

namespace {
using std::array;
using std::set;
using std::vector;
using Row = array<int, 32>;

void require(bool b) {
  if (!b) throw std::logic_error("verification failed");
}

int mod(int a) { return (a % 126 + 126) % 126; }
int code(int x, int u) { return x * 126 + mod(u); }
int h(int c) { return c / 126; }
int value(int c) { return 1 << h(c); }
int residue(int c) { return c % 126; }

int weight[32];
vector<int> menu[11][3];

void init() {
  for (int i = 1; i < 32; i++) weight[i] = weight[i >> 1] + (i & 1);
  for (int k = 0; k <= 10; k++)
    for (int j = 0; j < 3; j++)
      for (int x = 0; x <= k; x++) {
        // A positive exponent has the same power modulo 126 after adding six.
        // Thus 0,1,...,6 cover all nonnegative complementary exponents.
        for (int y = 0; y <= 6; y++)
          if ((x + 5 - 2 * (x % 2 ? k - j : j) - y) % 6 == 0)
            menu[k][j].push_back(code(x, (1 << x) + (1 << y)));
      }
}
Row baseRow(bool flipped) {
  Row x;
  for (int s = 0; s < 32; s++) {
    int r = weight[s];
    x[s] = code(flipped && s == 31 ? 0 : r, (1 << r) + (1 << (5 - r)));
  }
  return x;
}
// While scanning the red masks, subtract the known smaller blue differences.
// The remaining arrays are the t-fold blue differences, of degrees at most
// 5-t over the integers for F and 4-t modulo 126 for R.
struct Extension {
  int t;
  int startF[32], startR[32], odd[32];
  int lower[32]{};
  int f[32], r[32];
  Row current;
  vector<Row> out;
  long long nodes = 0;
  void visit(int s) {
    ++nodes;
    if (s == 32) {
      out.push_back(current);
      return;
    }
    int i = weight[s], k = t + i, p = odd[s], F = startF[s], R = startR[s];
    for (int j = s; j; j &= j - 1) p += h(current[s ^ (j & -j)]) % 2;
    if (s)
      for (int j = (s - 1) & s;; j = (j - 1) & s) {
        F += f[j];
        R += r[j];
        if (j == 0) break;
      }
    if (i > 5 - t && (F <= 0 || F > (1 << k) || (F & (F - 1)))) return;
    for (int z : menu[k][p % 3]) {
      // Sort red four-sets at t=0 and interchangeable singletons at t=2.
      if (t <= 1 && k <= 3 && h(z) != i) continue;
      if (t <= 1 && k == 4 && h(z) % 2 != i % 2) continue;
      if (t == 0 && k == 4 && s > 15 && h(z) < h(current[31 - 2 * (31 - s)]))
        continue;
      if (t == 2 && lower[s] && h(z) < h(current[lower[s]])) continue;
      f[s] = value(z) - F;
      r[s] = mod(residue(z) - R);
      if ((i > 5 - t && f[s]) || (i > 4 - t && r[s])) continue;
      current[s] = z;
      visit(s + 1);
    }
  }
  void run(const Row &base, const vector<const Row *> &parts,
           const vector<const Row *> &deletions) {
    t = int(deletions.size());
    out.clear();
    if (t == 2) {
      for (int i = 1; i < 32; i *= 2) {
        lower[i] = 0;
        for (int j = 1; j < i; j *= 2) {
          bool stable = true;
          for (auto x : deletions)
            for (int u = 0; u < 32; u++)
              if ((u & i) && !(u & j) && (*x)[u] != (*x)[u ^ i ^ j])
                stable = false;
          if (stable) lower[i] = j;
        }
      }
    }
    for (int s = 0; s < 32; s++) {
      startF[s] = value(base[s]);
      startR[s] = residue(base[s]);
      odd[s] = 0;
      for (auto x : parts) {
        startF[s] += value((*x)[s]) - value(base[s]);
        startR[s] += residue((*x)[s]) - residue(base[s]);
      }
      for (auto x : deletions) odd[s] += h((*x)[s]) % 2;
    }
    visit(0);
  }
};

void verify() {
  Row a = baseRow(false);
  Extension test;
  test.run(a, {}, {});
  auto rows = test.out;
  int excluded = 0, ordinary = 0, pairs = 0;
  for (auto &x : rows) {
    test.run(x, {}, {&x});
    auto cols = test.out;
    int z = 0;
    for (int s = 0; s < 32; s++)
      if (weight[s] == 3) {
        bool all = true;
        for (auto &y : cols)
          if (y[s] != x[s]) all = false;
        int dev = 0;
        for (int j = 1; j <= 16; j *= 2)
          if (!(s & j)) dev += residue(x[s | j]) - 18;
        if (dev % 126 && all) z++;
      }
    if (z) {
      ++excluded;
      continue;
    }
    require(x == a || x == baseRow(true));
    ++ordinary;
    std::vector<const Row *> affected;
    for (auto &y : cols) {
      if (y == x) continue;
      int cnt = 0;
      for (int s = 0; s < 32; s++)
        if (weight[s] == 3 && y[s] != x[s]) {
          require(y[s] == code(1, 3));
          ++cnt;
        }
      require(cnt == 1);
      if (y[7] != x[7]) affected.push_back(&y);
    }
    std::cout << "flipped " << (x != a) << " columns " << cols.size()
              << " at mask 7 " << affected.size() << std::endl;
    for (int i = 0; i < int(affected.size()); i++)
      for (int j = i; j < int(affected.size()); j++) {
        vector<const Row *> both{affected[i], affected[j]};
        test.run(x, both, both);
        require(test.out.empty());
        ++pairs;
      }
  }
  std::cout << "red rows " << rows.size() << " excluded " << excluded
            << " ordinary " << ordinary << " pair tests " << pairs << " nodes "
            << test.nodes << std::endl;
}
}  // namespace
int main() {
  init();
  verify();
}
