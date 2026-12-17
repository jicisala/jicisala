// Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
// Companion to onecolor.md. C++17, standard library.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
constexpr int N = 2 * 81 * 21 * 21;
int pc[64], inv[63], ed[5][5], em[10];
struct Entry {
  int p, q, f, g;
};
int mod(int a, int b) { return (a % b + b) % b; }
int mate(int m, int x, int o) {
  return mod(x + 5 - 2 * ((x & 1) ? m - o : o), 6);
}
Entry at(int m, int x, int o) {
  int y = mate(m, x, o);
  int f = 1 << x, fc = 1 << y, g = 1 << mod(m - x, 6),
      gc = 1 << mod(10 - m - y, 6);
  return {(f + fc) / 3, (g + gc) / 3, f, g};
}
Entry tab[7][6][7];
int key(int p, int q, int o, int z) {
  return ((mod(p, 21) * 21 + mod(q, 21)) * 2 + o) * 81 + z;
}
int power[5] = {1, 5, 25, 125, 625};
struct Choice {
  int code, x[4], a;
};
struct Row {
  vector<Choice> c;
  int idx[786];
};
Row rows[N];
int offset[5] = {0, 2, 8, 34, 160};
// Bucket the possible four incident colors and a five-set exponent.
// A prefix of the four colors fixes a contiguous range in each bucket.
void setup() {
  fill(begin(inv), end(inv), -1);
  for (int i = 0; i < 6; i++)
    inv[1 << i] = i;
  for (int i = 1; i < 64; i++)
    pc[i] = pc[i >> 1] + (i & 1);
  int n = 0;
  for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++)
      em[n] = (1 << i) + (1 << j), ed[i][j] = ed[j][i] = n++;
  for (int m = 0; m <= 6; m++)
    for (int x = 0; x < 6; x++)
      for (int o = 0; o <= 6; o++)
        tab[m][x][o] = at(m, x, o);
  for (int z = 0; z < 81; z++)
    for (int c = 0; c < 625; c++) {
      int p = 0, q = 0, odd = 0;
      Choice a{};
      a.code = c;
      for (int i = 0, d = 27; i < 4; i++, d /= 3) {
        int x = a.x[i] = (c / power[3 - i]) % 5;
        Entry e = tab[4][x][z / d % 3];
        p += e.p;
        q += e.q;
        odd += x % 2;
      }
      for (int bit = 0; bit < 2; bit++)
        for (int x = 0; x < 6; x++) {
          Entry e = tab[5][x][odd + bit];
          a.a = x;
          rows[key(e.p - p, e.q - q, bit, z)].c.push_back(a);
        }
    }
  for (Row &row : rows)
    if (row.c.size())
      for (int i = 0; i < 5; i++) {
        int l = 0;
        for (int t = 0; t <= power[i]; t++) {
          while (l < (int)row.c.size() && row.c[l].code < t * power[4 - i])
            ++l;
          row.idx[offset[i] + t] = l;
        }
      }
}
using V = array<int, 5>;
vector<V> perms;
struct Base {
  V u;
  int b;
};
vector<Base> bases;
// The lower ranks in the pure blue five-set equation contribute
// -4*11 for the first symmetric sum and 11-5*6+10*4-10*4 for the second.
void allbase() {
  V v = {0, 1, 2, 3, 4};
  do {
    perms.push_back(v);
  } while (next_permutation(v.begin(), v.end()));
  for (int z = 0; z < 3125; z++) {
    int p = 0, q = 0, o = 0;
    for (int i = 0; i < 5; i++) {
      v[i] = z / power[i] % 5;
      const auto &t = tab[4][v[i]][0];
      p += t.p;
      q += t.q;
      o += v[i] % 2;
    }
    for (int b = 0; b < 6; b++) {
      auto t = tab[5][b][o];
      if (mod(p - 4 * tab[0][0][0].p - t.p, 21) == 0 &&
          mod(q - 19 - t.q, 21) == 0)
        bases.push_back({v, b});
    }
  }
}
uint64_t stats[11];
int x[64], odd[64];
Row *rr[5];
int val[5][5];
vector<string> results;
void accept(int a, int y) {
  stats[8]++;
  string s;
  auto put = [&](int v) { s.push_back('0' + v); };
  for (int j = 0; j < 5; j++)
    put(x[31 - (1 << j)]);
  put(x[31]);
  put(a);
  put(y);
  for (int j = 0; j < 10; j++)
    put(x[32 + em[j]]);
  for (int j = 0; j < 10; j++)
    put(x[63 - em[j]]);
  for (int j = 0; j < 5; j++)
    put(x[63 - (1 << j)]);
  results.push_back(s);
}
// Match the incident color lists in increasing vertex order.
void go(int i, int p, int q, int f, int g, int o) {
  Row &R = *rr[i];
  int t = 0;
  for (int j = 0; j < i; j++)
    t = 5 * t + val[j][i];
  int lo = R.idx[offset[i] + t], hi = R.idx[offset[i] + t + 1];
  stats[2 + i] += hi - lo;
  for (int id = lo; id < hi; id++) {
    const Choice &r = R.c[id];
    auto h = tab[5][r.a][0];
    int pp = p, qq = q, ff = f + h.f, gg = g + h.g;
    x[63 - (1 << i)] = r.a;
    for (int j = i + 1; j < 5; j++) {
      int w = val[i][j] = r.x[j - 1];
      int mask = 63 - (1 << i) - (1 << j);
      x[mask] = w;
      auto l = tab[4][w][odd[mask]];
      pp += l.p;
      qq += l.q;
      ff -= l.f;
      gg -= l.g;
    }
    if (i < 4) {
      go(i + 1, pp, qq, ff, gg, o + (r.a & 1));
      continue;
    }
    int a = inv[mod(ff, 63)];
    if (a < 0)
      continue;
    auto out = tab[6][a][o + (r.a & 1)];
    if ((gg - out.g) % 63 || (pp - out.p) % 21 || (qq - out.q) % 21)
      continue;
    stats[7]++;
    int y = mate(6, a, o + (r.a & 1));
    if (y <= 4)
      accept(a, y);
  }
}
void process() {
  stats[0]++;
  int p = 0, q = 0, f = 0, g = 0;
  int sp[5] = {}, sq[5] = {};
  // The two degree-four interpolations on the full six-set.
  int coeff[4] = {5, -4, 3, -2};
  for (int i = 0; i < 64; i++)
    if (pc[i] <= 3) {
      int o = 0;
      for (int d = i; d; d &= d - 1)
        o += x[i - (d & -d)] & 1;
      auto e = tab[pc[i]][x[i]][o];
      int k = coeff[pc[i]];
      p += e.p * k;
      q += e.q * k;
      int sg = pc[i] % 2 ? 1 : -1;
      f += sg * e.f;
      g += sg * e.g;
      for (int j = 0; j < 5; j++)
        if (!((i >> j) & 1)) {
          sp[j] -= sg * e.p;
          sq[j] -= sg * e.q;
        }
    }
  for (int i = 0; i < 64; i++)
    if (pc[i] == 4) {
      int o = 0;
      for (int d = i; d; d &= d - 1)
        o += x[i - (d & -d)] & 1;
      odd[i] = o;
    }
  int z[5] = {};
  for (int i = 0; i < 5; i++)
    for (int j = 0; j < 5; j++)
      if (i != j)
        z[i] = z[i] * 3 + odd[63 - (1 << i) - (1 << j)] % 3;
  Row *cand[5][5];
  for (int i = 0; i < 5; i++)
    for (int u = 0; u < 5; u++) {
      Entry e = tab[4][u][0];
      cand[i][u] = &rows[key(sp[i] + e.p, sq[i] + e.q, u & 1, z[i])];
    }
  for (auto &b : bases) {
    int pp = p, qq = q, ff = f + (1 << b.b), gg = g + (1 << (5 - b.b));
    bool ok = true;
    for (int i = 0; i < 5; i++) {
      int u = b.u[i];
      rr[i] = cand[i][u];
      if (rr[i]->c.empty()) {
        ok = false;
        break;
      }
      Entry e = tab[4][u][0];
      pp += e.p;
      qq += e.q;
      ff -= e.f;
      gg -= e.g;
      x[31 - (1 << i)] = u;
    }
    if (!ok)
      continue;
    x[31] = b.b;
    stats[1]++;
    go(0, pp, qq, ff, gg, b.b % 2);
  }
}
vector<int> rep;
// Keep one representative for each edge-coloring orbit on five blues.
void reps() {
  vector<bool> v(1 << 20);
  for (int i = 0; i < 1 << 20; i++)
    if (!v[i]) {
      rep.push_back(i);
      for (auto p : perms) {
        int w = 0;
        for (int j = 0; j < 10; j++) {
          int a = em[j], l = 0, r = 4;
          while ((a & (1 << l)) == 0)
            l++;
          while ((a & (1 << r)) == 0)
            r--;
          w |= ((i >> (2 * j)) & 3) << (2 * ed[p[l]][p[r]]);
        }
        v[w] = true;
      }
    }
}
int main(int argc, char **argv) {
  setup();
  allbase();
  reps();
  cout << "reps " << rep.size() << " bases " << bases.size() << endl;
  if (argc != 4)
    return 2;
  int start = atoi(argv[1]), step = atoi(argv[2]), end = atoi(argv[3]);
  if (start < 0 || start >= step || step > 256 || end != int(rep.size()))
    return 2;
  for (int i = 0; i < 5; i++)
    x[32 + (1 << i)] = 1;
  x[32] = 1;
  for (int j = start; j < (int)rep.size() && j < end; j += step) {

    int u = rep[j];
    for (int l = 0; l < 10; l++)
      x[32 + em[l]] = (u >> (2 * l)) & 3;
    process();
  }
  for (auto n : stats)
    cout << n << " ";
  cout << endl;
  for (auto &s : results)
    cout << s << "\n";
}
