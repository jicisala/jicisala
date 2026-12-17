// Triple parity and at most 23 quartet parity errors. See quartet23.md.
// Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
using namespace std;
void check(bool ok) {
  if (!ok)
    abort();
}
struct Pattern {
  int red, blue;
  int missing[5];
  vector<int> marks;
};
vector<Pattern> reps;
namespace Signs {
// Pair graphs as in sparse55.cpp. E means odd pair exponent.
// M contains row masks of missing mixed edges.
vector<int> all;
int wt[1024], id[5][5], E[10][10], H[10];
int graphs = 0, tries = 0, hits = 0;
int p0, q0, M[5];
vector<int> L[3];
void init() {
  for (int i = 1; i < 1024; i++)
    wt[i] = wt[i & (i - 1)] + 1;
  for (int i = 0; i < 32; i++)
    L[wt[i] % 3].push_back(i);
  int cnt = 0;
  for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++)
      id[i][j] = id[j][i] = cnt++;
  for (int g = 0; g < 1024; g++) {
    int q[] = {0, 1, 2, 3, 4};
    bool ok = true;
    do {
      int t = 0;
      for (int i = 0; i < 5; i++)
        for (int j = i + 1; j < 5; j++)
          t |= ((g >> id[q[i]][q[j]]) & 1) << id[i][j];
      if (t < g) {
        ok = false;
        break;
      }
    } while (next_permutation(q, q + 5));
    if (ok)
      all.push_back(g);
  }
}
struct Perm {
  int p[5], row[32];
};
vector<Perm> autos[1024];
void sym() {
  for (int g : all) {
    Perm t = {{0, 1, 2, 3, 4}, {}};
    do {
      int image = 0;
      for (int i = 0; i < 5; i++)
        for (int j = i + 1; j < 5; j++)
          image |= ((g >> id[t.p[i]][t.p[j]]) & 1) << id[i][j];
      if (image == g) {
        for (int r = 0; r < 32; r++) {
          int v = 0;
          for (int i = 0; i < 5; i++)
            v |= ((r >> t.p[i]) & 1) << i;
          t.row[r] = v;
        }
        autos[g].push_back(t);
      }
    } while (next_permutation(t.p, t.p + 5));
  }
}
bool canon() {
  for (auto &p : autos[p0])
    for (auto &q : autos[q0]) {
      for (int i = 0; i < 5; i++) {
        int w = q.row[M[p.p[i]]];
        if (w < M[i])
          return false;
        if (w > M[i])
          break;
      }
    }
  return true;
}
// For each pair type and suffix of the ordered 28 edges, store the
// minimum number needed for each prescribed vector in (Z/3)^8.
int wt3[9] = {1, 3, 9, 27, 81, 243, 729, 2187, 6561};
unsigned char dp[3][29][6561];
constexpr int target = 23;
int plusk(int u, int k, int d) {
  int s = u / wt3[k] % 3;
  return u + ((s + d + 3) % 3 - s) * wt3[k];
}
int cv(int i, int j) { return ((i < 5) == (j < 5)) ? 1 : -1; }
int bad(int i, int j) { return E[i][j] ^ (cv(i, j) < 0); }
struct Link {
  int x, y, pos, sgn;
};
Link tags[210][6];
int masks[210], pairid[10][10], idx[45], itype[45], states[45], cost[45],
    included[210];
void linkinit() {
  for (int t = 0; t < 3; t++) {
    auto f = dp[t];
    fill(f[28], f[28] + 6561, 200);
    f[28][0] = 0;
    int pos = 28;
    for (int a = 6; a >= 0; a--)
      for (int b = 7; b > a; b--) {
        int r = ((a < 5 - t) == (b < 5 - t)) ? 1 : -1;
        pos--;
        for (int j = 0; j < 6561; j++) {
          int k = plusk(plusk(j, a, -r), b, -r);
          f[pos][j] = min(int(f[pos + 1][j]), 1 + f[pos + 1][k]);
        }
      }
  }
  int x = 0;
  for (int i = 0; i < 10; i++)
    for (int j = i + 1; j < 10; j++)
      pairid[i][j] = x++;
  int count = 0;
  for (int i = 0; i < 10; i++)
    for (int j = i + 1; j < 10; j++)
      for (int k = j + 1; k < 10; k++)
        for (int l = k + 1; l < 10; l++) {
          int tt[4] = {i, j, k, l}, id = 0;
          masks[count] = (1 << i) + (1 << j) + (1 << k) + (1 << l);
          for (int a = 0; a < 4; a++)
            for (int b = a + 1; b < 4; b++) {
              int e = -1, g = -1;
              for (int c = 0; c < 4; c++)
                if (c != a && c != b) {
                  int h = tt[c] - (c > a) - (c > b);
                  if (e < 0)
                    e = h;
                  else
                    g = h;
                }
              tags[count][id++] = {e, g, pairid[tt[a]][tt[b]],
                                   cv(i, j) * cv(k, l) * cv(tt[a], tt[b])};
            }
          count++;
        }
}
// Retain only a representative of each pattern modulo the
// stabilizer of the already normalized pair graph.
void record(int n) {
  hits++;
  for (const auto &r : reps)
    if (r.red == p0 && r.blue == q0 && equal(M, M + 5, r.missing) &&
        int(r.marks.size()) == n) {
      for (auto &p : autos[p0])
        for (auto &q : autos[q0]) {
          bool ok = true;
          for (int i = 0; i < 5; i++)
            if (q.row[M[p.p[i]]] != M[i])
              ok = false;
          if (!ok)
            continue;
          for (int m : r.marks) {
            int t = p.row[m & 31] + (q.row[m >> 5] << 5);
            if (find(included, included + n, t) == included + n) {
              ok = false;
              break;
            }
          }
          if (ok)
            return;
        }
    }
  Pattern r{};
  r.red = p0;
  r.blue = q0;
  copy(M, M + 5, r.missing);
  r.marks.assign(included, included + n);
  reps.push_back(r);
}
// states, idx, cost are the 45 residual vectors, current suffix
// indices and minima. Update only the six affected pairs.
void dfs(int depth, int n, int sum) {
  if (depth == 210) {
    check(sum == 0);
    record(n);
    return;
  }
  int old[6], oc[6];
  for (int a = 0; a < 6; a++) {
    auto g = tags[depth][a];
    int i = g.pos;
    old[a] = states[i];
    oc[a] = cost[i];
    sum -= oc[a];
    idx[i]++;
  }
  for (int b = 0; b <= 1; b++) {
    int s = sum;
    for (auto g : tags[depth]) {
      int i = g.pos;
      if (b)
        states[i] = plusk(plusk(states[i], g.x, -g.sgn), g.y, -g.sgn);
      s += cost[i] = dp[itype[i]][idx[i]][states[i]];
    }
    if (s <= 6 * (target - n - b)) {
      included[n] = masks[depth];
      dfs(depth + 1, n + b, s);
    }
  }
  for (int a = 0; a < 6; a++) {
    int i = tags[depth][a].pos;
    states[i] = old[a];
    cost[i] = oc[a];
    idx[i]--;
  }
}
void go() {
  int p = 0, m2 = 0, r[10]{};
  for (int i = 0; i < 10; i++)
    for (int j = i + 1; j < 10; j++) {
      int t = (i < 5) + (j < 5), y = 0, h = 0;
      for (int k = 0; k < 10; k++)
        if (k != i && k != j) {
          int s =
              (6 - bad(i, j) - cv(j, k) * bad(i, k) - cv(i, k) * bad(j, k)) % 3;
          y += s * wt3[h++];
        }
      int w = dp[t][0][y];
      int id = pairid[i][j];
      itype[id] = t;
      states[id] = y;
      cost[id] = w;
      p += w;
      r[i] += w;
      r[j] += w;
      m2 += bad(i, j);
    }
  int sum = 0;
  for (int w : r)
    sum += (w + 2) / 3;
  int lb = (sum + 3) / 4;
  if (m2 && lb <= target) {
    tries++;
    dfs(0, 0, p);
  }
}
void test() {
  if (!canon())
    return;
  graphs++;
  for (int i = 0; i < 5; i++)
    for (int j = 0; j < 5; j++) {
      int v = (M[i] >> j) & 1;
      E[i][j + 5] = E[j + 5][i] = 1 - v;
    }
  go();
}
void rows(int i) {
  if (i == 4) {
    int m = 0;
    for (int j = 0; j < 5; j++) {
      int v = H[j + 5] + 6;
      for (int k = 0; k < 4; k++)
        v -= (M[k] >> j) & 1;
      v %= 3;
      if (v == 2)
        return;
      m |= v << j;
    }
    if ((wt[m] - H[4]) % 3)
      return;
    M[4] = m;
    test();
    return;
  }
  for (int u : L[H[i] % 3]) {
    M[i] = u;
    rows(i + 1);
  }
}
void enumerate() {
  init();
  sym();
  linkinit();
  check(all.size() == 34);
  for (int p : all)
    for (int q : all)
      if (p <= q && (wt[p] - wt[q]) % 3 == 0) {

        p0 = p;
        q0 = q;
        fill(H, H + 10, 0);
        for (int i = 0; i < 5; i++)
          for (int j = 0; j < 5; j++)
            if (i != j) {
              H[i] += E[i][j] = (p >> id[i][j]) & 1;
              H[i + 5] += E[i + 5][j + 5] = (q >> id[i][j]) & 1;
            }
        rows(0);
      }
  printf("graphs %d searched %d patterns %d representatives %zu\n", graphs,
         tries, hits, reps.size());
}
} // namespace Signs
namespace Lift {
// Triple parity is now fixed. Only the blue inputs and their
// one-red extensions are needed. E indexes pairs and T their
// complementary triples inside B. Values may be reduced mod 63.
const int A = 31, B = 992;
int H, M[5], edge[10][10], wt[1024], E[10], T[10];
bool defects[1024];
int cp(int e) { return 1 << ((e % 6 + 6) % 6); }
int r63(int x) { return (x % 63 + 63) % 63; }
int r7(int x) { return (x % 7 + 7) % 7; }
struct Value {
  int f, g, p, q;
  Value operator+(Value b) const {
    return {f + b.f, g + b.g, p + b.p, q + b.q};
  }
  Value operator-(Value b) const {
    return {f - b.f, g - b.g, p - b.p, q - b.q};
  }
  // Normalize the discrepancy of P-Q so a wrong blue pair contributes one.
  int d() const { return r7(5 * (p - q)); }
};
int complement(int n, int x, int o) {
  return (x + 5 - 2 * ((x & 1) ? n - o : o) + 12) % 6;
}
Value at(int n, int x, int o) {
  int y = complement(n, x, o);
  return {cp(x), cp(n - x), cp(x) + cp(y), cp(n - x) + cp(10 - n - y)};
}
Value triple[1024][2], quartet[1024][5], base[1024];
void init(const Pattern &pat) {
  bool swap = pat.marks.size() == 22;
  H = swap ? pat.red : pat.blue;
  fill(M, M + 5, 0);
  fill(defects, defects + 1024, false);
  for (int i = 0; i < 5; i++)
    for (int j = 0; j < 5; j++)
      if (pat.missing[i] >> j & 1) {
        if (swap)
          M[j] |= 1 << i;
        else
          M[i] |= 1 << j;
      }
  for (int t : pat.marks)
    defects[swap ? ((t >> 5) | ((t & 31) << 5)) : t] = true;
  int k = 0;
  for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++) {
      edge[i + 5][j + 5] = H >> k & 1;
      E[k] = ((1 << i) | (1 << j)) << 5;
      T[k] = B ^ E[k];
      k++;
    }
  for (int i = 0; i < 5; i++)
    for (int j = 0; j < 5; j++)
      edge[i][j + 5] = 1 - (M[i] >> j & 1);
  for (int s = 1; s < 1024; s++) {
    wt[s] = wt[s & (s - 1)] + 1;
    int i = wt[s & A], n = wt[s];
    base[s] = at(n, i, (i & 1) ? n - i : i);
    if (n == 3) {
      int o = 0;
      for (int a = 0; a < 10; a++)
        for (int b = a + 1; b < 10; b++)
          if (s >> a & 1 && s >> b & 1)
            o += edge[a][b];
      for (int j = 0; j <= 1; j++)
        triple[s][j] = at(3, i ^ (2 * j), o) - base[s];
    }
    if (n == 4)
      for (int x = 0; x < 5; x++)
        quartet[s][x] = at(4, x, (i & 1) ? 4 - i : i) - base[s];
  }
}
// For each mixed profile keep just the information the star test uses.
struct Mixed {
  int x2, defsel;
  uint8_t hit[10], T3[10];
};
using Vec = array<int, 10>;
int key(const Vec &v) {
  int n = 0;
  for (int x : v)
    n = 7 * n + r7(x);
  return n;
}
unordered_multimap<int, Mixed> mixed;
int nx = 0, nd = 0, Ui[5], Q4[10];
struct Mark {
  int red, j;
} miss[25], marked[50];
// The cubic-incidence key is a vector in (Z/7)^10, in base 7.
void gen(int depth, Mixed z) {
  if (depth < 10) {
    for (int s = 0; s <= z.hit[depth]; s++) {
      z.T3[depth] += s;
      gen(depth + 1, z);
      z.T3[depth] -= s;
    }
    return;
  }
  for (int y = 0; y < 1 << nd; y++) {
    z.defsel = y;
    Vec v{};
    for (int j = 0; j < 10; j++) {
      v[j] = -Q4[j];
      for (int t = 0; t < nd; t++)
        if (marked[t].j == j && ((y >> t) & 1))
          v[j]++;
      for (int a = 0; a < 10; a++)
        if ((E[a] & T[j]) == E[a])
          v[j] += z.T3[a];
      for (int i = 0; i < 5; i++)
        if (T[j] >> (i + 5) & 1)
          v[j] -= Ui[i];
    }
    mixed.emplace(key(v), z);
  }
}
void premix() {
  nx = nd = 0;
  mixed.clear();
  fill(Q4, Q4 + 10, 0);
  Mixed z{};
  for (int a = 0; a < 5; a++)
    for (int i = 0; i < 5; i++)
      if (M[a] >> i & 1)
        miss[nx++] = {a, i};
  for (int j = 0; j < 10; j++)
    for (int a = 0; a < 5; a++) {
      int t = E[j] | (1 << a);
      int d = triple[t][0].d();
      z.T3[j] += d;
      if (triple[t][1].d() != d) {
        z.hit[j]++;
        check(r7(triple[t][1].d() - d) == 1);
      }
      if (defects[T[j] | (1 << a)]) {
        Q4[j] += 3;
        marked[nd++] = {a, j};
      }
    }
  check(nd <= 4 && nx <= 6);
  for (int x = 0; x < 1 << nx; x++) {
    z.x2 = x;
    fill(Ui, Ui + 5, 0);
    for (int i = 0; i < nx; i++)
      Ui[miss[i].j] += (x >> i & 1) ? 2 : 5;
    gen(0, z);
  }
}
struct Pure {
  int h, t, u[5], b;
  Value p2, p3, p4;
};
struct Pure4 {
  int u[5], b;
  Value val;
};
vector<Pure4> pent[63][63];
// Index blue quartet and quintet exponents by required size-two
// discrepancy sum minus size-three discrepancy sum.
void prebase() {
  for (auto &r : pent)
    for (auto &x : r)
      x.clear();
  for (int n = 0; n < 3125; n++) {
    Pure4 row{};
    int odd = 0, y = n;
    for (int i = 0; i < 5; i++) {
      int s = B ^ (32 << i), x = row.u[i] = y % 5;
      y /= 5;
      if ((x & 1) != defects[s])
        goto skip;
      row.val = row.val + quartet[s][x];
      odd += x & 1;
    }
    for (int b = 0; b < 6; b++) {
      row.b = b;
      Value need = at(5, b, odd) - base[B] - row.val;
      pent[r63(need.p)][r63(need.q)].push_back(row);
    }
  skip:;
  }
}
long long count0 = 0, count1 = 0;
void testpair(Pure p, const Mixed &z);
void run() {
  count0 = count1 = 0;
  premix();
  prebase();
  printf("mixed %zu\n", mixed.size());
  fflush(stdout);
  for (int h = H; h < 1024; h++)
    if ((h & H) == H) {
      int U[5]{}, P[10]{};
      Value p2{};
      for (int j = 0; j < 10; j++)
        if (h >> j & 1) {
          p2 = p2 + (at(2, (H >> j & 1) ? 1 : 2, 0) - base[E[j]]);
          for (int i = 0; i < 5; i++)
            if (E[j] >> (5 + i) & 1)
              U[i]++;
        }
      for (int j = 0; j < 10; j++) {
        for (int i = 0; i < 5; i++)
          if (T[j] >> (5 + i) & 1)
            P[j] += U[i];
        for (int t = 0; t < 10; t++)
          if ((E[t] & T[j]) == E[t])
            P[j] += 3 * (h >> t & 1);
      }
      for (int t = 0; t < 1024; t++) {
        Value p3{};
        int d[10];
        for (int j = 0; j < 10; j++) {
          auto v = triple[T[j]][t >> j & 1];
          p3 = p3 + v;
          d[j] = v.d();
        }
        Value need = p2 - p3;
        auto &lista = pent[r63(need.p)][r63(need.q)];
        if (lista.empty())
          continue;
        Vec c;
        for (int j = 0; j < 10; j++) {
          c[j] = P[j] - 5 * d[j];
          for (int a = 0; a < 10; a++)
            if (wt[T[j] & T[a]] == 2)
              c[j] -= d[a];
        }
        for (const auto &row : lista) {
          count0++;
          Vec v = c;
          for (int j = 0; j < 10; j++)
            for (int i = 0; i < 5; i++)
              if (E[j] >> (5 + i) & 1)
                v[j] += quartet[B ^ (32 << i)][row.u[i]].d();
          auto x = mixed.equal_range(key(v));
          for (auto a = x.first; a != x.second; a++) {
            count1++;
            Pure p{h, t, {}, row.b, p2, p3, row.val};
            copy(row.u, row.u + 5, p.u);
            testpair(p, a->second);
          }
        }
      }
    }
  printf("base %lld hits %lld\n", count0, count1);
}
// For one fixed red and a fixed set of marked quartets of exponent
// two, index mixed quartet assignments by the two quartic tests on
// five inputs. Constant parity makes the deletion counts independent
// of the particular assignment of exponents.
struct Star {
  int mask, base3[10], active[10], color[10][2];

  Value W[1024], row[1024][5];
  vector<int> valid[5][63][63];
  int out[63][63];

  int dodd[5];
  void init(int a, int sel) {
    mask = 1 << a;
    for (int i = 0; i < 5; i++)
      dodd[i] = defects[B ^ (32 << i)];
    for (int j = 0; j < 10; j++) {
      int t = E[j] | mask;
      active[j] = triple[t][1].d() != triple[t][0].d();
      base3[j] = 0;
      for (int h = 0; h < 5; h++)
        base3[j] += triple[E[j] | (1 << h)][0].d();
      bool bad = defects[T[j] | mask], two = false;
      for (int r = 0; r < nd; r++)
        if (marked[r].j == j && marked[r].red == a && (sel >> r & 1))
          two = true;
      color[j][0] = two ? 2 : bad ? 0 : 1;
      color[j][1] = two ? 2 : bad ? 4 : 3;
      for (int i = 0; i < 5; i++)
        if (E[j] >> (i + 5) & 1)
          dodd[i] += color[j][0] & 1;
    }
    for (int i = 0; i < 5; i++) {
      for (auto &r : valid[i])
        for (auto &v : r)
          v.clear();
    }
    for (int w = 0; w < 1024; w++) {
      W[w] = {};
      fill(row[w], row[w] + 5, Value{});
      bool dup = false;
      for (int j = 0; j < 10; j++) {
        if ((w >> j & 1) && color[j][0] == 2) {
          dup = true;
          break;
        }
        int x = color[j][w >> j & 1];
        auto v = quartet[T[j] | mask][x];
        W[w] = W[w] + v;
        for (int i = 0; i < 5; i++)
          if (E[j] >> (i + 5) & 1)
            row[w][i] = row[w][i] + v;
      }
      if (dup)
        continue;
      for (int i = 0; i < 5; i++)
        for (int x = 0; x < 6; x++) {
          auto d = at(5, x, dodd[i]) - base[(B ^ (32 << i)) | mask] - row[w][i];
          valid[i][r63(d.p)][r63(d.q)].push_back(w);
        }
    }
    for (auto &r : out)
      fill(r, r + 63, 0);
    // At the six-set the complement is an all-red quartet.
    for (int y = 0; y < 5; y++)
      if ((y & 1) == defects[A ^ mask]) {
        int x = complement(4, y, 4);
        out[r63(cp(x) + cp(y) - 18)][r63(cp(6 - x) + cp(4 - y) - 33)] |= 1 << y;
      }
  }
  bool passes(const Pure &p, const Mixed &z) {
    Value lower[5], s2 = p.p2;
    for (int i = 0; i < 5; i++)
      lower[i] = quartet[B ^ (32 << i)][p.u[i]];
    int a = 0;
    while ((1 << a) != mask)
      a++;
    for (int j = 0; j < 10; j++) {
      auto d3 = triple[T[j]][p.t >> j & 1];
      auto d2 = (at(2,
                    (H >> j & 1)     ? 1
                    : (p.h >> j & 1) ? 2
                                     : 0,
                    0) -
                 base[E[j]]);
      for (int i = 0; i < 5; i++) {
        if (E[j] >> (i + 5) & 1)
          lower[i] = lower[i] - d3;
        else
          lower[i] = lower[i] + d2;
      }
    }
    for (int t = 0; t < nx; t++)
      if (miss[t].red == a) {
        int s = (32 << miss[t].j) | mask;
        auto val = at(2, (z.x2 >> t & 1) * 2, 1) - base[s];
        s2 = s2 + val;
        for (int i = 0; i < 5; i++)
          if (i != miss[t].j)
            lower[i] = lower[i] + val;
      }
    // A nonconstant triple contribution is forced at either endpoint
    // of its total count interval. Otherwise allow either exponent.
    int free = 0, fixed = 0;
    for (int j = 0; j < 10; j++) {
      int c = z.T3[j] - base3[j];
      if (!active[j] || (c > 0 && c < z.hit[j]))
        free |= 1 << j;
      else if (c)
        fixed |= 1 << j;
    }
    for (int mask3 = free;; mask3 = (mask3 - 1) & free) {
      int t = mask3 | fixed;
      Value r[5];
      copy(lower, lower + 5, r);
      auto s3 = p.p3;
      for (int j = 0; j < 10; j++) {
        auto v = triple[E[j] | mask][t >> j & 1];
        s3 = s3 + v;
        for (int i = 0; i < 5; i++)
          if (!(E[j] >> (i + 5) & 1))
            r[i] = r[i] - v;
      }
      auto coeff = p.p4 - s3 - s3 + s2 + s2 + s2;
      for (int w : valid[0][r63(r[0].p)][r63(r[0].q)]) {
        auto q6 = coeff + W[w];
        int ymask = out[r63(q6.p)][r63(q6.q)];
        if (!ymask)
          continue;
        bool validrows = true;
        for (int i = 1; i < 5; i++) {
          auto &v = valid[i][r63(r[i].p)][r63(r[i].q)];
          if (!binary_search(v.begin(), v.end(), w)) {
            validrows = false;
            break;
          }
        }
        if (validrows)
          return true;
      }
      if (!mask3)
        break;
    }
    return false;
  }
};
Star stars[16][5];
long long sumleft[6];
int aw[5];
void testpair(Pure p, const Mixed &z) {
  for (int i = 0; i < 5; i++) {
    auto &s = stars[z.defsel][aw[i]];
    if (!s.mask)
      s.init(aw[i], z.defsel);
    if (!s.passes(p, z))
      return;
    sumleft[i]++;
  }
}
void solve(const Pattern &r) {
  init(r);
  printf("quartets %zu blue %d missing", r.marks.size(), H);
  for (int t : M)
    printf(" %d", t);
  printf("\n");
  for (int i = 0; i < 5; i++)
    aw[i] = i;
  stable_sort(aw, aw + 5, [](int i, int j) { return wt[M[i]] > wt[M[j]]; });
  for (auto &row : stars)
    for (auto &s : row)
      s.mask = 0;
  fill(sumleft, sumleft + 6, 0);
  run();
  printf("after stars");
  for (int i = 0; i < 5; i++)
    printf(" %lld", sumleft[i]);
  printf("\n");
  check(sumleft[4] == 0);
}
} // namespace Lift
int main() {
  Signs::enumerate();
  check(Signs::graphs == 32534 && Signs::hits == 21 && reps.size() == 4);
  for (const auto &r : reps)
    Lift::solve(r);
}
