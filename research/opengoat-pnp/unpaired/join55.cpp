// Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
// Companion to onecolor.md. C++17, standard library.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
constexpr U ONE = 0x1111111111111111ULL;
constexpr U SEV = ONE * 7;
constexpr U HI = ONE * 8;
// Sixteen parallel sums mod 7, stored as four-bit digits.
U add(U a, U b) {
  U v = a + b, t = ((v + ONE) & HI) >> 3;
  return v - 7 * t;
}
int pc[1024], edge[10], indexOf[32];
string base;
int mod(int a, int b) { return (a % b + b) % b; }
using Arr = array<int, 30>;
struct Rec {
  int k;
  Arr z;
  U code;
  string s;
};
vector<Rec> rows[1024];
struct Quad {
  int f, g, p, q;
};
Quad makeval(int m, int x, int o) {
  int y = mod(x + 5 - 2 * ((x & 1) ? m - o : o), 6);
  int f = 1 << x, g = 1 << mod(m - x, 6);
  return {f, g, (f + (1 << y)) / 3, (g + (1 << mod(10 - m - y, 6))) / 3};
}
U code(const Arr &z) {
  U x = 0;
  for (int j = 0; j < 16; j++)
    x |= U(mod(z[j], 7)) << (4 * j);
  return x;
}
Arr target;
int bval[32];
void begin_base() {
  for (int i = 1; i < 1024; i++)
    pc[i] = (i & 1) + pc[i >> 1];
  int n = 0;
  for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++) {
      edge[n] = (1 << i) | (1 << j);
      indexOf[edge[n]] = n;
      ++n;
    }
}
Quad blue[32];
void makebase(const string &s) {
  base = s.substr(0, 6);
  target.fill(0);
  for (int i = 0; i < 5; i++)
    bval[31 ^ (1 << i)] = s[i] - 48;
  bval[31] = s[5] - 48;
  for (int i = 0; i < 32; i++) {
    int o = 0;
    for (int d = i; d; d &= d - 1)
      o += bval[i - (d & -d)] % 2;
    auto v = blue[i] = makeval(pc[i], bval[i], o);
    for (int j = 0; j < 5; j++) {
      int sg = pc[i & (31 ^ (1 << j))] % 2 ? -1 : 1;
      target[j] += sg * (v.p + v.f);
      target[5 + j] += sg * (v.q + v.g);
    }
  }
  // F^c+4F = 3(P+F), scale the rows by 1/3 below or the target by 3 here.
  for (int i = 0; i < 10; i++)
    target[i] *= 3;
  for (int i = 0; i < 10; i++) {
    int T = 31 ^ edge[i];
    for (int j = 0; j < 5; j++)
      if (!((T >> j) & 1)) {
        auto h = blue[T + (1 << j)], g = makeval(4, 0, 0);
        target[10 + 2 * i] -= h.p - g.p;
        target[11 + 2 * i] -= h.q - g.q;
      }
  }
}
// First ten coordinates are the two fourth-level transforms.
// The other twenty are mixed quartic coefficients of the discrepancies.
void readrow(string s) {
  if (s.size() != 33 || s.substr(0, 6) != base)
    throw logic_error("label");
  int k = 0, x[32] = {1};
  for (int i = 0; i < 5; i++)
    x[1 << i] = 1;
  for (int i = 0; i < 10; i++) {
    x[edge[i]] = s[8 + i] - 48;
    k |= (!(x[edge[i]] % 2)) << i;
    x[31 ^ edge[i]] = s[18 + i] - 48;
  }

  for (int i = 0; i < 5; i++)
    x[31 ^ (1 << i)] = s[28 + i] - 48;
  x[31] = s[6] - 48;
  Arr z{};
  Quad h[32];
  for (int i = 0; i < 32; i++) {
    int o = bval[i] & 1;
    for (int d = i; d; d &= d - 1)
      o += x[i - (d & -d)] & 1;
    h[i] = makeval(pc[i] + 1, x[i], o);
    for (int j = 0; j < 5; j++) {
      int sg = pc[i & (31 ^ (1 << j))] % 2 ? -1 : 1;
      z[j] += sg * h[i].f;
      z[5 + j] += sg * h[i].g;
    }
  }
  for (int i = 0; i < 10; i++) {
    int T = 31 ^ edge[i];
    auto e = makeval(4, 1, 3), g = makeval(3, 1, 2);
    int p = h[T].p - e.p, q = h[T].q - e.q;
    for (int d = T; d; d &= d - 1) {
      auto v = h[T - (d & -d)];
      p -= v.p - g.p;
      q -= v.q - g.q;
    }
    z[10 + 2 * i] = p;
    z[11 + 2 * i] = q;
  }
  rows[k].push_back({k, z, code(z), s});
}
U tested, full, pass;
void verify(Rec *a, Rec *b, Rec *c, Rec *d, Rec *e) {
  full++;
  for (int i = 0; i < 30; i++)
    if ((a->z[i] + b->z[i] + c->z[i] + d->z[i] + e->z[i] - target[i]) %
        (i < 10 ? 63 : 21))
      return;
  pass++;
  for (auto row : {a, b, c, d, e})
    if (row->s != "000000141111111111111111111111111")
      throw logic_error("nonstandard extension");
  if (pass <= 10)
    cout << "hit " << a->s << " " << b->s << " " << c->s << " " << d->s << " "
         << e->s << "\n";
}
struct Item {
  Rec *a, *b;
  U key;
  int next;
};
struct Dict {
  vector<int> head;
  vector<Item> v;
  size_t hash(U x) { return ((x * 0x9e3779b97f4a7c15ULL) >> (64 - bits)); }
  int bits;
  void init(size_t size) {
    v.clear();
    bits = 2;
    while ((1ull << bits) < size * 2)
      bits++;
    head.assign(1ull << bits, -1);
  }
  void push(Rec *a, Rec *b) {
    U t = add(a->code, b->code);
    int i = int(hash(t));
    v.push_back({a, b, t, head[i]});
    head[i] = int(v.size()) - 1;
  }
  // The packed key accelerates lookup. Test the full equations at each hit.
  void find(U t, Rec *a, Rec *b, Rec *c) {
    int j = head[hash(t)];
    while (j != -1) {
      auto &p = v[j];
      if (p.key == t && pc[p.a->k] <= pc[c->k] && pc[p.b->k] <= pc[c->k])
        verify(a, b, c, p.a, p.b);
      j = p.next;
    }
  }
};
using Tri = array<int, 3>;
vector<Tri> jobs[59049];
vector<array<int, 1024>> perms;
void symmetry() {
  perms.clear();
  array<int, 5> p = {0, 1, 2, 3, 4};
  do {
    bool ok = true;
    for (int i = 0; i < 5; i++)
      ok &= base[i] == base[p[i]];
    if (!ok)
      continue;
    array<int, 1024> r{};
    int n = 0;
    for (int i = 0; i < 5; i++)
      for (int j = i + 1; j < 5; j++)
        r[1 << (n++)] = 1 << indexOf[(1 << p[i]) + (1 << p[j])];
    for (int k = 1; k < 1024; k++)
      r[k] = r[k & (k - 1)] | r[k & -k];
    perms.push_back(r);
  } while (next_permutation(p.begin(), p.end()));
}
bool before(int i, int j) { return pc[i] > pc[j] || (pc[i] == pc[j] && i < j); }
bool canonical(int a, int b, int c) {
  for (auto &t : perms) {
    int i = t[a], j = t[b], k = t[c];
    if (before(j, i))
      swap(i, j);
    if (before(k, j))
      swap(k, j);
    if (before(j, i))
      swap(i, j);
    if (Tri{i, j, k} < Tri{a, b, c})
      return false;
  }
  return true;
}
int encode(int d, int h) {
  int v = 0;
  for (int i = 0; i < 10; i++)
    v = v * 3 + ((d >> i) & 1) * 2 + ((h >> i) & 1);
  return v;
}
// Choose the three largest error graphs. Every used edge must occur
// three times, so the remaining two graphs have prescribed edge totals.
void solve() {
  vector<int> v;
  for (int i = 0; i < 1024; i++)
    if (rows[i].size())
      v.push_back(i);
  sort(v.begin(), v.end(), before);
  symmetry();
  size_t count = 0;
  for (int i = 0; i < v.size(); i++)
    for (int j = i; j < v.size(); j++) {
      int a = v[i], b = v[j], u = a | b;

      for (int k = j; k < v.size(); k++) {
        int c = v[k], E = u | c;
        if (3 * pc[E] > pc[a] + pc[b] + 3 * pc[c])
          continue;
        int one = (a ^ b ^ c) & ~(a & b & c), two = E & ~(one | (a & b & c));
        if (pc[one] > pc[c])
          continue;
        if (!canonical(a, b, c))
          continue;
        jobs[encode(one, two)].push_back({a, b, c});
        count++;
      }
    }
  U goal = code(target);
  Dict dict;
  for (int i = 0; i < 59049; i++)
    if (!jobs[i].empty()) {
      int d = 0, h = 0;
      for (int j = 9, m = i; j >= 0; j--, m /= 3) {
        if (m % 3 == 2)
          d |= 1 << j;
        else if (m % 3 == 1)
          h |= 1 << j;
      }
      vector<pair<int, int>> pairs;
      size_t len = 0;
      for (int t = h;; t = (t - 1) & h) {
        int a = d | t, b = d | (h ^ t);
        if (a <= b && rows[a].size() && rows[b].size()) {
          pairs.emplace_back(a, b);
          len += rows[a].size() * rows[b].size();
        }
        if (!t)
          break;
      }
      if (!len)
        continue;
      dict.init(len);
      for (auto [a, b] : pairs)
        for (auto &x : rows[a])
          for (auto &y : rows[b])
            dict.push(&x, &y);
      for (auto m : jobs[i]) {
        int a = m[0], b = m[1], c = m[2];
        tested += U(rows[a].size()) * rows[b].size() * rows[c].size();
        for (auto &x : rows[a])
          for (auto &y : rows[b]) {
            U need = add(goal, SEV - add(x.code, y.code));
            for (auto &z : rows[c]) {
              U key = add(need, SEV - z.code);
              dict.find(key, &x, &y, &z);
            }
          }
      }
    }
  cout << base << " " << count << " " << tested << " " << full << " " << pass
       << endl;
}
int main(int argc, char **argv) {
  begin_base();
  for (int i = 1; i < argc; i++) {
    for (auto &r : rows)
      r.clear();
    for (auto &j : jobs)
      j.clear();
    tested = full = pass = 0;
    ifstream in(argv[i]);
    string s;
    if (!(in >> s))
      return 2;
    makebase(s);
    do {
      readrow(s);
    } while (in >> s);
    solve();
  }
}
