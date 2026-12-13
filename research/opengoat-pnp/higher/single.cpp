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
using Perm = array<int, 32>;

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
vector<Perm> perms;
void init() {
  for (int i = 1; i < 32; i++) weight[i] = weight[i >> 1] + (i & 1);
  int p[] = {1, 2, 4, 8, 16};
  do {
    Perm r{};
    for (int i = 0; i < 32; i++)
      for (int j = 0; j < 5; j++)
        if (i & (1 << j)) r[i] |= p[j];
    perms.push_back(r);
  } while (std::next_permutation(p, p + 5));
  for (int k = 2; k <= 10; k++)
    for (int j = 0; j < 3; j++)
      for (int x = 0; x <= k; x++) {
        // A positive exponent has the same power modulo 126 after adding six.
        // Thus 0,1,...,6 cover all nonnegative complementary exponents.
        for (int y = 0; y <= 6; y++)
          if ((x + 5 - 2 * (x % 2 ? k - j : j) - y) % 6 == 0)
            menu[k][j].push_back(code(x, (1 << x) + (1 << y)));
      }
}
Row image(const Row &x, const Perm &p) {
  Row y;
  for (int i = 0; i < 32; i++) y[i] = x[p[i]];
  return y;
}
Row baseRow(bool flipped) {
  Row x;
  for (int s = 0; s < 32; s++) {
    int r = weight[s];
    x[s] = code(flipped && s == 31 ? 0 : r, (1 << r) + (1 << (5 - r)));
  }
  return x;
}
struct Matching {
  int active;
  Row row;
};
vector<Matching> predicted(const Row &base) {
  vector<Matching> list;
  for (int a = 1; a < 32; a++)
    if (weight[a] == 2)
      for (int b = a + 1; b < 32; b++)
        if (weight[b] == 2 && !(a & b)) {
          int active = a | b;
          Row x = base;
          for (int s = 0; s < 32; s++) {
            int m = s & active;
            if (weight[m] != 2) continue;
            bool pair = m == a || m == b;
            x[s] = code(weight[s] + (pair ? 1 : -1),
                        residue(base[s]) + (pair ? 12 : -6));
          }
          list.push_back({active, x});
        }
  require(list.size() == 15);
  return list;
}

// While scanning the red masks, subtract the known smaller blue differences.
// The remaining arrays are the t-fold blue differences, of degrees at most
// 5-t over the integers for F and 4-t modulo 126 for R.
struct Extension {
  int t;
  int startF[32], startR[32], odd[32];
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
      // For two blues, the five red singleton exponents may be sorted.
      if (t == 2 && i == 1 && s > 1 && h(z) < h(current[s >> 1])) continue;
      f[s] = value(z) - F;
      r[s] = mod(residue(z) - R);
      if ((i > 5 - t && f[s]) || (i > 4 - t && r[s])) continue;
      current[s] = z;
      visit(s + 1);
    }
  }
  void run(const Row &base, const vector<const Row *> &pairs,
           const vector<const Row *> &deletions) {
    t = int(deletions.size());
    out.clear();
    for (int s = 0; s < 32; s++) {
      startF[s] = value(base[s]);
      startR[s] = residue(base[s]);
      odd[s] = 0;
      for (auto x : pairs) {
        startF[s] += value((*x)[s]) - value(base[s]);
        startR[s] += residue((*x)[s]) - residue(base[s]);
      }
      for (auto x : deletions) odd[s] += h((*x)[s]) % 2;
    }
    visit(0);
  }
  void only(const Row &x) const { require(out.size() == 1 && out[0] == x); }
};

void verify(bool flipped) {
  Row a = baseRow(flipped);
  auto m = predicted(a);
  Extension test;
  test.run(a, {}, {&a, &a});
  auto sorted = test.out.size();
  set<Row> pool;
  for (auto &x : test.out)
    for (auto &p : perms) pool.insert(image(x, p));
  auto total = pool.size();
  require(pool.erase(a) == 1);
  for (auto &b : m) require(pool.erase(b.row) == 1);
  for (auto &x : pool) require(h(x[0]) == 1);
  auto exotic = pool.size();
  // Any nonstandard blue pair with h=1 is isolated even among other
  // nonstandard pairs. Choose one representative per red permutation orbit.
  vector<const Row *> rows{&a};
  for (auto &b : m) rows.push_back(&b.row);
  for (auto &x : pool) rows.push_back(&x);
  int reps = 0, foreign = 0;
  for (auto &x : pool) {
    bool least = true;
    for (auto &p : perms)
      if (image(x, p) < x) {
        least = false;
        break;
      }
    if (!least) continue;
    ++reps;
    for (int j = 0; j < int(rows.size()); j++)
      for (int k = std::max(j, 1); k < int(rows.size()); k++) {
        vector<const Row *> z{&x, rows[j], rows[k]};
        test.run(a, z, z);
        require(test.out.empty());
        ++foreign;
      }
  }
  // Remaining blue triangles may use the base row or one matching per edge.
  int triples = 0, rainbow = 0;
  for (int i = 0; i <= 15; i++)
    for (int j = i; j <= 15; j++)
      for (int k = j; k <= 15; k++) {
        vector<const Row *> z{rows[i], rows[j], rows[k]};
        test.run(a, z, z);
        ++triples;
        if (j == 0)
          test.only(*rows[k]);
        else if (i > 0 && i < j && j < k &&
                 m[i - 1].active == m[j - 1].active &&
                 m[j - 1].active == m[k - 1].active) {
          test.only(a);
          ++rainbow;
        } else
          require(test.out.empty());
      }
  // Four vertices spanning exactly two disjoint exceptional edges.
  int disjoint = 0;
  for (int i = 1; i <= 15; i++)
    for (int j = i; j <= 15; j++) {
      auto x = rows[i], y = rows[j];
      test.run(a, {x, y}, {x, x, y, y});
      require(test.out.empty());
      ++disjoint;
    }
  // For four or five blues, zero, one, three or four vertices of the
  // exceptional clique give the base, and two give the corresponding edge.
  for (int t : {4, 5}) {
    test.run(a, {}, vector<const Row *>(t, &a));
    test.only(a);
    for (auto &b : m) {
      vector<const Row *> d(t, &b.row);
      d[0] = d[1] = &a;
      test.run(a, {&b.row}, d);
      test.only(b.row);
    }
    for (int active = 0; active < 32; active++)
      if (weight[active] == 4) {
        vector<const Row *> trio;
        for (auto &b : m)
          if (b.active == active) trio.push_back(&b.row);
        require(trio.size() == 3);
        auto three = trio;
        three.resize(t, &a);
        test.run(a, trio, three);
        test.only(a);
        auto six = trio;
        six.insert(six.end(), trio.begin(), trio.end());
        test.run(a, six, vector<const Row *>(t, &a));
        test.only(a);
      }
  }
  std::cout << "flipped " << flipped << " sorted " << sorted << " pair rows "
            << total << " exotic " << exotic << " representatives " << reps
            << " exotic tests " << foreign << " triples " << triples
            << " rainbow " << rainbow << " disjoint " << disjoint << " nodes "
            << test.nodes << "\n";
}
}  // namespace
int main() {
  init();
  verify(false);
  verify(true);
}
