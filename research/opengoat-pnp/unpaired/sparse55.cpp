// Triple parity under two sparsity hypotheses, ten bits modulo 63.
// Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
// See sparse55.md and the follow-up six-set check in sparse55.py.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <utility>
#include <vector>
using namespace std;
// Bits 0..4 are red, 5..9 blue. E is pair adjacency. H,C,A,Z
// are the per-vertex d,c,w,z of the note, respectively. M lists
// the row masks of missing mixed edges.
vector<int> all;
int pw(int e) { return 1 << (e % 6); }
int wt[1024], id[5][5], E[10][10], H[10], C[10], A[10], Z[10], P3[4][4],
    Q3[4][4], R[10], B[10];
long long graphs = 0;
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
  for (int i = 0; i <= 3; i++)
    for (int o = 0; o <= 3; o++) {
      int r = (i & 1) ? 3 - o : o, y = (i + 5 - 2 * r + 6) % 6;
      P3[i][o] = pw(y) - pw(5 - i);
      Q3[i][o] = pw(7 - y) - pw(2 + i);
    }
}
struct Tri {
  int mask, dp, dq;
};
Tri E3[120];
bool avail[1024][3125];
int geom[5] = {1, 5, 25, 125, 625};
long long cnt[7][7]{};
int picks[22];
// Tabulate all degree vectors (in base 5) of supergraphs.
void graphmap() {
  for (int x = 0; x < 1024; x++) {
    int k = 0;
    for (int i = 0; i < 5; i++)
      for (int j = i + 1; j < 5; j++)
        if (x >> id[i][j] & 1)
          k += geom[i] + geom[j];
    for (int t = x;; t = (t - 1) & x) {
      avail[t][k] = true;
      if (!t)
        break;
    }
  }
}
// Choose the mixed pairs with exponent two row by row.
bool possible(int k, int b, int c, int d, int e, int f) {
  if (k == 5)
    return !(b | c | d | e | f);
  for (int v = M[k];; v = (v - 1) & M[k]) {
    if (wt[v] == Z[k] && b >= (v & 1) && c >= (v >> 1 & 1) &&
        d >= (v >> 2 & 1) && e >= (v >> 3 & 1) && f >= (v >> 4 & 1) &&
        possible(k + 1, b - (v & 1), c - (v >> 1 & 1), d - (v >> 2 & 1),
                 e - (v >> 3 & 1), f - (v >> 4 & 1)))
      return true;
    if (!v)
      break;
  }
  return false;
}
using U = unsigned long long;
struct Down {
  int u[5], b, c;
};
int up[3][63][63]{};
vector<Down> down[63][63];
// down is indexed by the discrepancy at the pure five-set minus
// the raw quartet sum. up stores viable pairs of pure quartet
// exponents by neighbor residue and the sum on seven quartets.
void build_pure() {
  auto change = [](int i, int x) {
    int bad = (x ^ i) & 1, r = bad ? 4 - i : i, y = (x + 5 - 2 * r + 6) % 6;
    return make_pair(pw(x) + pw(y) - pw(i) - pw(5 - i),
                     pw(4 - x) + pw(6 - y) - pw(4 - i) - pw(1 + i));
  };
  for (int k = 0; k < 3125; k++) {
    int n = k, odd = 0, p = 0, q = 0, r = 0, s = 0;
    Down a{};
    for (int j = 0; j < 5; j++) {
      int x = a.u[j] = n % 5;
      n /= 5;
      odd += x & 1;
      auto f = change(0, x), g = change(1, x);
      p += f.first;
      q += f.second;
      r += g.first;
      s += g.second;
    }
    for (int b = 0; b < 6; b++) {
      int y = (b + 5 - 2 * ((b & 1) ? 5 - odd : odd) + 6) % 6;
      a.b = b;
      a.c = 5 - y;
      down[(630 + pw(b) + pw(y) - 33 - p) % 63]
          [(630 + pw(5 - b) + pw(5 - y) - 33 - q) % 63]
              .push_back(a);
    }
    for (int i = 0; i < 5; i++)
      for (int j = 0; j < 5; j++) {
        auto f = change(0, i), g = change(0, j);
        int x = (630 + r + f.first + g.first) % 63,
            y = (630 + s + f.second + g.second) % 63;
        up[(6 + (i & 1) + (j & 1) - (5 - odd)) % 3][x][y] |= 1 << (5 * i + j);
      }
  }
}
// sw exchanges the factors. Return a bit set of compatible pairs
// (h(B),5-h(A)), in the same order in both orientations.
U survivors(int k, bool sw) {
  int at = sw ? 0 : 5, code = sw ? p0 : q0;
  int Uv[5], Vv[5], W = 0;
  for (int i = 0; i < 5; i++) {
    int v = i + at, z = sw ? C[v] - Z[v] : Z[v];
    Uv[i] = -27 * A[v] - 9 * C[v] + 27 * z;
    Vv[i] = -9 * A[v] + 18 * C[v] - 27 * z;
    W += A[v];
  }
  bool bad[120]{};
  for (int i = 0; i < k; i++)
    bad[picks[i]] = true;
  int P[120], Q[120], rt[120], mask[120], dp = -27 * (W / 2), dq = -9 * (W / 2);
  for (int t = 0; t < 120; t++) {
    int m = mask[t] = E3[t].mask;
    int i = 3 - wt[(m >> at) & 31], o = 0;
    for (int u = 0; u < 10; u++)
      if (m >> u & 1)
        for (int v = u + 1; v < 10; v++)
          if (m >> v & 1)
            o += E[u][v];
    int x = bad[t] ? i ^ 2 : i, r = rt[t] = (x & 1) ? 3 - o : o,
        y = (x + 5 - 2 * r + 6) % 6;
    P[t] = pw(x) + pw(y) - pw(i) - pw(5 - i);
    Q[t] = pw(3 - x) + pw(7 - y) - pw(3 - i) - pw(i + 2);
    if (!i)
      dp -= P[t], dq -= Q[t];
  }
  U ans = 0;
  for (int g = code; g < 1024; g++)
    if ((g & code) == code) {
      int deg[5]{};
      for (int i = 0; i < 5; i++)
        for (int j = i + 1; j < 5; j++)
          if (g >> id[i][j] & 1)
            deg[i]++, deg[j]++;
      if (!equal(deg, deg + 5, A + at))
        continue;
      int allow[5][5]{};
      bool good = true;
      for (int t = 0; t < 120; t++) {
        int m = (mask[t] >> at) & 31;
        if (wt[m] != 3)
          continue;
        int p = 5 * P[t], q = 5 * Q[t], a = -1, b = -1;
        for (int j = 0; j < 120; j++)
          if (wt[mask[t] & mask[j]] == 2)
            p += P[j], q += Q[j];
        for (int i = 0; i < 5; i++)
          if (m >> i & 1) {
            p -= Uv[i];
            q -= Vv[i];
            for (int j = i + 1; j < 5; j++)
              if ((m >> j & 1) && (g >> id[i][j] & 1))
                p += 81, q += 27;
          } else if (a < 0)
            a = i;
          else
            b = i;
        allow[a][b] = up[(3 - rt[t]) % 3][(6300 + p) % 63][(6300 + q) % 63];
        if (!allow[a][b]) {
          good = false;
          break;
        }
      }
      if (!good)
        continue;
      for (const auto &v : down[(6300 + dp) % 63][(6300 + dq) % 63]) {
        good = true;
        for (int i = 0; i < 5 && good; i++)
          for (int j = i + 1; j < 5; j++)
            if (!(allow[i][j] >> (5 * v.u[i] + v.u[j]) & 1)) {
              good = false;
              break;
            }
        if (good)
          ans |= 1ull << (sw ? 6 * v.c + v.b : 6 * v.b + v.c);
      }
    }
  return ans;
}
void chk(int k, bool mixed = false) {
  if (k == 0)
    return;
  int row = mixed ? 6 : k;
  int sum = 0;
  for (int i = 0; i < 10; i++)
    sum += (i < 5 ? 1 : -1) * Z[i];
  cnt[row][0]++;
  if (sum)
    return;
  cnt[row][1]++;
  int g = 0, h = 0;
  for (int i = 0; i < 5; i++)
    g += geom[i] * A[i], h += geom[i] * A[i + 5];
  if (!avail[p0][g] || !avail[q0][h])
    return;
  cnt[row][2]++;
  if (!possible(0, Z[5], Z[6], Z[7], Z[8], Z[9]))
    return;
  cnt[row][3]++;
  U b = survivors(k, false);
  if (!b)
    return;
  cnt[row][4]++;
  U r = survivors(k, true);
  if (!r)
    return;
  cnt[row][5]++;
  if (!(b & r))
    return;
  cnt[row][6]++;

  printf("%d parity %d %d ", k, p0, q0);
  for (int t : M)
    printf("%d ", t);
  for (int i = 0; i < k; i++)
    printf(" (%d)", E3[picks[i]].mask);
  printf(" A ");
  for (int x : A)
    printf("%d", x);
  printf(" Z ");
  for (int x : Z)
    printf("%d", x);
  printf("\n");
}
int initA[10], initZ[10];

int add[49][49], sub[49][49];
void bitinit() {
  for (int i = 0; i < 49; i++)
    for (int j = 0; j < 49; j++) {
      add[i][j] = ((i / 7 + j / 7) % 7) * 7 + (i % 7 + j % 7) % 7;
      sub[i][j] = ((7 + i / 7 - j / 7) % 7) * 7 + (7 + i % 7 - j % 7) % 7;
    }
}
// For all nonempty sets with at most five errors, choose the errors
// in decreasing order. Represent all options for the last one as a
// bit set, intersecting constraints from the ten vertices.
struct Bits {
  U low = 0, high = 0;
  void set(int i) {
    if (i < 64)
      low |= 1ull << i;
    else
      high |= 1ull << (i - 64);
  }
  bool any() const { return low || high; }
  bool has(int i) const {
    return i < 64 ? (low >> i & 1) : (high >> (i - 64) & 1);
  }
  void merge(Bits b) {
    low |= b.low;
    high |= b.high;
  }
  void keep(Bits b) {
    low &= b.low;
    high &= b.high;
  }
};
Bits earlier[121];
void sparse(int val[10][49], unsigned char use[121][11]) {
  int order[10];
  Bits ok[10][49]{}, prefix;
  for (int j = 0; j <= 120; j++) {
    earlier[j] = prefix;
    prefix.set(j);
  }
  for (int i = 0; i < 10; i++) {
    order[i] = i;
    Bits masks[49]{};
    for (int j = 0; j < 120; j++)
      masks[use[j][i]].set(j);
    for (int v = 0; v < 49; v++)
      if (val[i][v] >= 0)
        for (int d = 0; d < 49; d++)
          ok[i][d].merge(masks[sub[v][d]]);
  }
  auto score = [](int i) { return (5 - H[i]) * (1 + C[i]); };
  sort(order, order + 10, [&](int i, int j) { return score(i) < score(j); });
  // Index 120 is a dummy error with zero shift. Prepending dummies
  // gives all lengths from one to five with no duplication.
  for (int n = 4; n <= 120; n++) {
    for (int j = 3; j < (n == 120 ? 121 : n); j++) {
      for (int l = 2; l < (j == 120 ? 121 : j); l++) {
        int pre[10];
        for (int i = 0; i < 10; i++)
          pre[i] = add[add[use[j][i]][use[n][i]]][use[l][i]];
        for (int k = 1; k < (l == 120 ? 121 : l); k++) {
          Bits option = earlier[k];
          for (int i : order) {
            option.keep(ok[i][add[pre[i]][use[k][i]]]);
            if (!option.any())
              break;
          }
          if (!option.any())
            continue;
          for (int t = 0; t < k; t++)
            if (option.has(t)) {
              for (int i = 0; i < 10; i++) {
                int v = val[i][add[add[pre[i]][use[k][i]]][use[t][i]]];
                if (v < 0)
                  abort();
                A[i] = v / 8;
                Z[i] = v % 8;
              }
              int len = 0;
              for (int a : {n, j, l, k, t})
                if (a != 120)
                  picks[len++] = a;
              chk(len);
            }
        }
      }
    }
  }
}
void smalltest() {
  int pos[2][10], num[2] = {0, 0};
  unsigned char use[121][11]{};
  int other[101], n = 0, val[10][49];
  U ok[10][49]{};
  for (int j = 0; j < 120; j++) {
    int d = 7 * E3[j].dp + E3[j].dq;
    for (int i = 0; i < 11; i++)
      use[j][i] = (E3[j].mask >> i & 1) ? add[d][d] : d;
    if (E3[j].mask < 32)
      pos[0][num[0]++] = j;
    else if ((E3[j].mask & 31) == 0)
      pos[1][num[1]++] = j;
    else
      other[n++] = j;
  }
  other[n++] = 120;
  for (int i = 0; i < 10; i++) {
    fill(val[i], val[i] + 49, -1);
    for (int w = H[i]; w <= 4; w++)
      for (int z = 0; z <= C[i]; z++) {
        int p = (700 - (i < 5 ? 9 : 27) * w - 9 * C[i] + 27 * z - initA[i]) % 7;
        int q =
            (700 - (i < 5 ? 27 : 9) * w + 18 * C[i] - 27 * z - initZ[i]) % 7;
        int need = 7 * p + q;
        val[i][need] = 8 * w + z;
        for (int d = 0; d < 49; d++)
          ok[i][d] |= 1ull << sub[need][d];
      }
  }
  sparse(val, use);
  // For at most one mixed error, enumerate all pure error sets.
  // self gives their shifts on the same side, off the common shift
  // on the other side. Each Choice stores its 49-bit allowance for
  // the common shift from the opposite side.
  unsigned char self[10][1024]{}, off[2][1024]{};
  for (int c = 0; c < 2; c++)
    for (int j = 0; j < 10; j++) {
      for (int s = 0; s < (1 << j); s++) {
        int t = s + (1 << j);
        off[c][t] = add[off[c][s]][use[pos[c][j]][10]];
        for (int i = 5 * c; i < 5 * (c + 1); i++)
          self[i][t] = add[self[i][s]][use[pos[c][j]][i]];
      }
    }
  struct Choice {
    int s;
    U t;
  };
  Choice v[2][1024];
  int nn[2];
  for (int j : other) {
    U mask[10][49];
    for (int i = 0; i < 10; i++)
      for (int d = 0; d < 49; d++)
        mask[i][d] = ok[i][add[d][use[j][i]]];
    for (int c = 0; c < 2; c++) {
      nn[c] = 0;
      for (int s = 0; s < 1024; s++) {
        U b = ~0ull;
        for (int i = 5 * c; i < 5 * c + 5; i++)
          b &= mask[i][self[i][s]];
        if (b)
          v[c][nn[c]++] = {s, b};
      }
      if (!nn[c])
        break;
    }
    if (!nn[0] || !nn[1])
      continue;
    for (int u = 0; u < nn[0]; u++)
      for (int z = 0; z < nn[1]; z++) {
        int s = v[0][u].s, t = v[1][z].s;
        if (!(v[0][u].t >> off[1][t] & 1) || !(v[1][z].t >> off[0][s] & 1))
          continue;
        for (int i = 0; i < 10; i++) {
          int d = add[use[j][i]][i < 5 ? add[self[i][s]][off[1][t]]
                                       : add[self[i][t]][off[0][s]]];
          int w = val[i][d];
          if (w < 0)
            abort();
          A[i] = w / 8;
          Z[i] = w % 8;
        }
        int k = 0;
        if (j < 120)
          picks[k++] = j;
        for (int i = 0; i < 10; i++) {
          if (s >> i & 1)
            picks[k++] = pos[0][i];
          if (t >> i & 1)
            picks[k++] = pos[1][i];
        }
        chk(k, true);
      }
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
void test() {
  if (!canon())
    return;
  graphs++;
  int S = 0, T = 0, count = 0;
  for (int i = 0; i < 10; i++)
    R[i] = B[i] = 0;
  for (int i = 0; i < 5; i++) {
    C[i] = wt[M[i]];
    C[i + 5] = 0;
  }
  for (int i = 0; i < 5; i++)
    for (int j = 0; j < 5; j++) {
      int v = (M[i] >> j) & 1;
      E[i][j + 5] = E[j + 5][i] = 1 - v;
      C[j + 5] += v;
    }
  for (int i = 0; i < 8; i++)
    for (int j = i + 1; j < 9; j++)
      for (int k = j + 1; k < 10; k++) {
        int r = (i < 5) + (j < 5) + (k < 5), o = E[i][j] + E[i][k] + E[j][k],
            p = P3[r][o], q = Q3[r][o];
        R[i] += p;
        R[j] += p;
        R[k] += p;
        B[i] += q;
        B[j] += q;
        B[k] += q;
        S += p;
        T += q;
        int x = r ^ 2, y = (x + 5 - 2 * ((r & 1) ? 3 - o : o) + 12) % 6;
        int dp = (1008 + pw(x) + pw(y) - pw(r) - pw(5 - r) - p) * 2 % 7;
        int dq =
            (1008 + pw(3 - x) + pw(7 - y) - pw(3 - r) - pw(2 + r) - q) * 2 % 7;
        E3[count++] = {(1 << i) + (1 << j) + (1 << k), dp, dq};
      }
  for (int i = 0; i < 10; i++)
    initA[i] = (2 * (R[i] + S) + 63000) % 7,
    initZ[i] = (2 * (B[i] + T) + 63000) % 7;
  smalltest();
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
int main(int argc, char **argv) {
  int s = 0;
  init();
  build_pure();
  sym();
  graphmap();
  bitinit();
  if (all.size() != 34)
    abort();
  for (int p : all)
    for (int q : all)
      if (p <= q && (wt[p] - wt[q]) % 3 == 0) {
        // Optional worker number 0..3. Without an argument, run all.
        if (argc == 2 && (s++ % 4) != atoi(argv[1]))
          continue;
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
  printf("graphs %lld\n", graphs);
  for (int i = 1; i < 7; i++) {
    printf("%d", i);
    for (auto y : cnt[i])
      printf(" %lld", y);
    printf("\n");
  }
}