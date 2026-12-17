// Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
// Companion to onecolor.md. C++17, standard library.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
int pc[32], pw[6] = {1, 2, 4, 8, 16, 32};

int mod(int v, int m) { return (v % m + m) % m; }
int coeff(int *a, int i) {
  int s = 0;
  for (int j = i;; j = (j - 1) & i) {
    s += (pc[j] % 2 ? -1 : 1) * a[j];
    if (!j)
      break;
  }
  return s;
}
using C = array<unsigned char, 32>;
vector<C> signs, values;
void phi() {
  // Combine halves to realize all signs with Walsh coefficients zero at levels
  // 0,1,4,5.
  map<array<int, 8>, vector<int>> opt;
  for (int i = 0; i < 65536; i++) {
    int x[16] = {};
    for (int j = 0; j < 16; j++)
      if ((i >> j) & 1)
        for (int k = 0; k < 16; k++)
          x[k] += pc[j & k] % 2 ? -1 : 1;
    if (x[0] % 3 || x[15] % 3)
      continue;
    array<int, 8> h{};
    for (int j = 0; j < 4; j++) {
      h[j] = mod(x[1 << j], 3);
      h[4 + j] = mod(x[15 ^ (1 << j)], 3);
    }
    opt[h].push_back(i);
  }
  for (auto &z : opt) {
    auto h = z.first;
    for (int j = 0; j < 4; j++)
      h[j] = mod(-h[j], 3);
    if (!opt.count(h))
      continue;
    for (auto a : z.second)
      for (auto b : opt.at(h)) {
        C s{};
        for (int j = 0; j < 16; j++) {
          s[j] = (a >> j) & 1;
          s[16 + j] = (b >> j) & 1;
        }
        signs.push_back(s);
      }
  }
}
// Generate each four-bit face from the first 15 values. The full
// coefficients of F and G-z_B vanish. Match all degree-three coefficients.
void residue() {
  const int n = 14348907;
  vector<pair<unsigned, int>> st[2];
  for (int b = 0; b < 2; b++) {
    int a[16], g[16];
    for (int v = 0; v < n; v++) {
      int k = v, s = 0, t = 0;
      for (int j = 0; j < 15; j++) {
        int y = k % 3;
        k /= 3;
        a[j] = 1 << y;
        g[j] = (1 << ((pc[j] + b + 5 - y) % 3)) - (1 << (pc[j] + b));
        int sg = pc[j] % 2 ? -1 : 1;
        s -= sg * a[j];
        t -= sg * g[j];
      }
      a[15] = mod(s, 7);
      g[15] = mod(t, 7);
      if (a[15] * (g[15] + (1 << (4 + b))) % 7 != (1 << ((6 + b) % 3)))
        continue;
      int h = -1;
      for (int i = 0; i < 3; i++)
        if (a[15] == (1 << i))
          h = i;
      if (h < 0)
        continue;
      unsigned m = 0;
      for (int j = 0; j < 4; j++) {
        int e = 15 ^ (1 << j);
        m = 7 * m + mod(coeff(a, e), 7);
        m = 7 * m + mod(coeff(g, e), 7);
      }
      st[b].emplace_back(m, v + h * n);
    }
    sort(st[b].begin(), st[b].end());
    cout << "halves " << b << " " << st[b].size() << endl;
  }
  size_t j = 0;
  for (auto &p : st[0]) {
    while (j < st[1].size() && st[1][j].first < p.first)
      j++;
    for (size_t l = j; l < st[1].size() && st[1][l].first == p.first; l++) {
      C v{};
      int x = p.second, y = st[1][l].second;
      for (int i = 0; i < 16; i++) {
        v[i] = x % 3;
        x /= 3;
        v[16 + i] = y % 3;
        y /= 3;
      }
      values.push_back(v);
    }
  }
}
// Pair a binary sign table with a residue table, then reflect.
void go() {
  uint64_t m = 0, n = 0, k = 0, r = 0;
  map<string, uint64_t> hits;
  for (auto &s : signs) {
    int z[32];
    for (int i = 0; i < 32; i++) {
      int d = s[i] ? 0 : 2;
      for (int j = i; j; j &= j - 1)
        d += s[i] != s[i - (j & -j)];
      z[i] = mod(5 - 2 * d, 6);
    }
    for (auto &v : values) {
      int h[32], f[32], g[32], p[32], q[32];
      bool ok = true;
      for (int i : {0, 1, 2, 4, 8, 16, 3, 5, 6, 9, 10, 12, 17, 18, 20, 24}) {
        if (v[i] + (v[i] % 2 != s[i] ? 3 : 0) > 2 + pc[i]) {
          ok = false;
          break;
        }
      }
      if (!ok)
        continue;
      m++;
      for (int i = 0; i < 32; i++) {
        h[i] = v[i] + (v[i] % 2 != s[i] ? 3 : 0);
        int y = (h[i] + z[i]) % 6;
        if (y > 8 - pc[i]) {
          ok = false;
          break;
        }
        f[i] = pw[h[i]];
        g[i] = pw[(2 + pc[i] - h[i] + 6) % 6];
        p[i] = f[i] + pw[y];
        q[i] = g[i] + pw[(8 - pc[i] - y + 6) % 6] - (1 << pc[i]) -
               (1 << (5 - pc[i]));
        g[i] -= 1 << pc[i];
      }
      if (!ok)
        continue;
      n++;
      for (int i = 0; i < 32; i++)
        if (pc[i] >= 3) {
          if (coeff(p, i) % 63 || coeff(q, i) % 63) {
            ok = false;
            break;
          }
        }
      if (!ok)
        continue;
      k++;
      for (int i = 0; i < 32; i++)
        if (pc[i] >= 4) {
          if (coeff(f, i) % 63 || coeff(g, i) % 63) {
            ok = false;
            break;
          }
        }
      if (!ok)
        continue;
      for (int u : h)
        if (u != 2)
          throw logic_error("nonstandard red pair");
      string t = to_string(h[0]);
      for (int j = 0; j < 5; j++)
        t += to_string(h[1 << j]);
      sort(t.begin() + 1, t.end());
      hits[t]++;
      r++;
    }
  }
  if (r != 1)
    throw logic_error("unexpected red pair count");
  cout << "through " << m << " " << n << " " << k << " " << r << endl;
  for (auto &p : hits)
    cout << p.first << " " << p.second << endl;
}
int main() {
  for (int i = 1; i < 32; i++)
    pc[i] = pc[i >> 1] + (i & 1);
  phi();
  cout << "sign " << signs.size() << endl;
  residue();
  cout << "mod seven " << values.size() << endl;
  go();
}
