// Published by 宋尚儒 (Shangru Song). Computation by OpenAI Codex.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;
int rev;
int mod(int x, int m = 63) { return (x % m + m) % m; }
// Recover the complementary residue from the number o of odd immediate
// predecessors.
int mate(int m, int x, int o) {
  return mod(x + 5 - 2 * ((x & 1) ? m - o : o), 6);
}
struct E {
  int f, g, p, q;
  E operator+(E b) const { return {f + b.f, g + b.g, p + b.p, q + b.q}; }
  E operator-(E b) const { return {f - b.f, g - b.g, p - b.p, q - b.q}; }
  E operator*(int k) const { return {f * k, g * k, p * k, q * k}; }
};
E D[7][6][7];
int key(int f, int g, int p, int q) {
  return ((mod(f) * 63 + mod(g)) * 63 + mod(p)) * 63 + mod(q);
}
using V = array<int, 5>;
using W = array<int, 6>;
struct Mult {
  W c{};
  E data{};
  int odd = 0;
};
vector<Mult> U4, W4, M4, A5;
void all(vector<Mult> &v, int n, int m, int o, int start = 0, Mult z = {}) {
  if (!n) {
    v.push_back(z);
    return;
  }
  for (int x = start; x <= m; x++) {
    Mult y = z;
    y.c[x]++;
    y.data = y.data + D[m][x][o];
    y.odd += x % 2;
    all(v, n - 1, m, o, x, y);
  }
}
struct Answer {
  int ia, x, y;
};
unordered_map<int, vector<Answer>> options[6];
// Generate sorted quartet and quintet labels. The dictionary accounts for both
// reflection tests on six points and the two quintic rank-five sums.
void setup() {
  for (int m = 0; m <= 6; m++)
    for (int x = 0; x <= 5; x++)
      for (int o = 0; o <= 6; o++) {
        int y = mate(m, x, o);
        int f = 1 << x, g = 1 << mod(m - x, 6);
        D[m][x][o] = {f, g, f + (1 << y), g + (1 << mod(10 - m - y, 6))};
      }
  all(U4, 5, 4, 4 * rev);
  all(W4, 10, 4, 3 + rev);
  all(M4, 4, 4, 3 + rev);
  all(A5, 5, 5, 0);
  for (int b = 0; b <= 5; b++)
    for (int j = 0; j < int(A5.size()); j++) {
      auto &a = A5[j];
      E d = a.data + D[5][b][0];
      for (int y = 0; y <= 4; y++) {
        int x = mate(4, y, 4 - 4 * rev), o = b % 2 + a.odd;
        if (mate(6, x, o) != y)
          continue;
        E r = D[6][x][o];
        options[b][key(r.f - d.f, r.g - d.g, r.p, r.q)].push_back({j, x, y});
      }
    }
}
uint64_t stats[16]{};

struct Rec {
  int m0, m2, iw, ia, x, y;
};
int pc[1024], edge[10], ind[32];
int graph, inner, triType;
int choose2(int i, int j) { return ind[(1 << i) | (1 << j)]; }
struct Scenario {
  // e = graph of blue pairs with exponent one. bit i of t means that the pure
  // triple omitting edge i has three odd predecessors.
  int e, t, miss;
};
vector<Scenario> scenarios;
void start() {
  setup();
  for (int i = 1; i < 1024; i++)
    pc[i] = pc[i >> 1] + (i & 1);
  int l = 0;
  for (int j = 1; j < 5; j++)
    for (int i = 0; i < j; i++) {
      int m = (1 << i) | (1 << j);
      edge[l] = m;
      ind[m] = l++;
    }
  for (int e : {63, 1023 - (1 << choose2(0, 1)) - (1 << choose2(2, 3))}) {
    int t = 0;
    for (int i = 0; i < 10; i++) {
      int c = 0;
      for (int j = 0; j < 10; j++)
        if (!(edge[i] & edge[j]))
          c += (e >> j) & 1;
      if (c == 3)
        t |= 1 << i;
      else if (c != (e == 63 ? 1 : 2))
        throw logic_error("triangle");
    }
    scenarios.push_back({e, t, e & 63});
  }
}
struct Base {
  V u;
  int b, e, t;
};
struct Group {
  int ext, n0, n1, iu, b;
  E low2, low3;
  vector<Base> bases;
  vector<Rec> rr[3];
};
vector<Group> groups;
struct Aut {
  V p;
  int image[1024];
};
vector<Aut> autos;
void automorphisms() {
  autos.clear();
  V p{0, 1, 2, 3, 4};
  do {
    Aut g{p, {}};
    for (int m = 1; m < 1024; m++) {
      int w = m & -m;
      int v = edge[pc[w - 1]], u = 0;
      for (int j = 0; j < 5; j++)
        if ((v >> j) & 1)
          u |= 1 << p[j];
      g.image[m] = g.image[m - w] | (1 << ind[u]);
    }
    if (g.image[graph] == graph)
      autos.push_back(g);
  } while (next_permutation(p.begin(), p.end()));
}
int nontri;
// Canonicalize the pure blue data in order of quartet labels, exponent-two
// pairs, then exponent-two triples. No red-extension data are canonicalized.
void generateBases() {
  map<array<int, 5>, int> index;
  for (int iu = 0; iu < int(U4.size()); iu++) {
    V u{};
    int k = 0;
    for (int c = 0; c < 5; c++)
      for (int j = 0; j < U4[iu].c[c]; j++)
        u[k++] = c;
    do {
      vector<const Aut *> fixed;
      bool ok = true;
      for (auto &g : autos) {
        V v{};
        for (int i = 0; i < 5; i++)
          v[g.p[i]] = u[i];
        if (v < u) {
          ok = false;
          break;
        }
        if (v == u)
          fixed.push_back(&g);
      }
      if (!ok)
        continue;
      for (int e = 0; e < 1024; e++)
        if (!(e & graph)) {
          vector<const Aut *> fixes;
          bool keep = true;
          for (auto g : fixed) {
            if (g->image[e] < e) {
              keep = false;
              break;
            }
            if (g->image[e] == e)
              fixes.push_back(g);
          }
          if (!keep)
            continue;
          E b2 = D[2][1][0] * pc[graph] + D[2][2][0] * pc[e] +
                 D[2][0][0] * (10 - pc[graph] - pc[e]);
          for (int t = 0; t < 1024; t++) {
            bool good = true;
            for (auto g : fixes)
              if (g->image[t] < t) {
                good = false;
                break;
              }
            if (!good)
              continue;
            int n0 = pc[t & triType], n1 = pc[t] - n0;
            E b3 = D[3][rev][3] * (pc[triType] - n0) + D[3][2 + rev][3] * n0 +
                   D[3][rev][nontri] * (10 - pc[triType] - n1) +
                   D[3][2 + rev][nontri] * n1;
            E v = D[0][0][0] - D[1][0][0] * 5 + b2 - b3 + U4[iu].data;
            for (int b = 0; b <= 5; b++) {
              E h = v - D[5][b][U4[iu].odd];
              if (mod(h.p) || mod(h.q))
                continue;
              array<int, 5> id = {pc[e], n0, n1, iu, b};
              auto z = index.emplace(id, int(groups.size()));
              if (z.second)
                groups.push_back({pc[e], n0, n1, iu, b, b2, b3});
              groups[z.first->second].bases.push_back({u, b, e, t});
              stats[2]++;
            }
          }
        }
    } while (next_permutation(u.begin(), u.end()));
  }
  stats[0] = groups.size();
}
int pairValue(int type, int v) {
  return type && v == 4 ? (type == 1 ? 0 : 2) : 1;
}
int mixedMask(int type) { return type ? inner : graph; }
E mixed(int n, int i, int l, int j) {
  return D[3][1][3] * (n - i) + D[3][3][3] * i + D[3][1][2] * (l - j) +
         D[3][3][2] * j;
}
// Intersect the four rank-six equations with the precomputed dictionary.
void generateRows(Group &g, int type) {
  E b0 = D[0][0][0], B1 = D[1][0][0] * 5 + D[1][1][0], b4 = U4[g.iu].data;
  E B2 = g.low2 + D[2][1][1] * 4 + D[2][pairValue(type, 4)][1];
  int n = pc[mixedMask(type)];
  for (int m0 = 0; m0 <= n; m0++)
    for (int m2 = 0; m2 <= 10 - n; m2++) {
      E B3 = g.low3 + mixed(n, m0, 10 - n, m2);
      E a = B1 - b0 - B2 + B3 - b4, r = b0 * 5 - B1 * 4 + B2 * 3 - B3 * 2 + b4;
      for (int iw = 0; iw < int(W4.size()); iw++) {
        E w = W4[iw].data;
        auto p =
            options[g.b].find(key(a.f - w.f, a.g - w.g, r.p + w.p, r.q + w.q));
        if (p == options[g.b].end())
          continue;
        for (auto &s : p->second) {
          g.rr[type].push_back({m0, m2, iw, s.ia, s.x, s.y});
          stats[1]++;
        }
      }
    }
}
struct Local {
  int im, a, i, j;
};
int tag(E v) { return mod(v.p) / 3 * 21 + mod(v.q) / 3; }
vector<Local> lists[7][2][441];
// Bucket the five-set equations by the two required residues, pure quartet
// parity and number of remaining mixed triples with three odd predecessors.
void makeLocal() {
  for (int n = 0; n <= 6; n++)
    for (int bit = 0; bit < 2; bit++)
      for (int im = 0; im < int(M4.size()); im++)
        for (int a = 0; a < 6; a++)
          for (int i = 0; i <= n; i++)
            for (int j = 0; j <= 6 - n; j++) {
              E r = D[5][a][M4[im].odd + bit] - M4[im].data +
                    mixed(n, i, 6 - n, j);
              lists[n][bit][tag(r)].push_back({im, a, i, j});
            }
}
using U = uint64_t;
struct Node {
  int n, d0, d2;
};
struct Info {
  Node nd[5];
  unordered_map<U, vector<int>> realizations;
};
Info info[3];
// Index all 1024 choices of exponent-three mixed triples by their two colored
// degrees at all five vertices.
void prepareGraphs(int type) {
  auto &f = info[type];
  int mask = mixedMask(type);
  for (int i = 0; i < 5; i++) {
    int d = 0;
    for (int j = 0; j < 10; j++)
      if (edge[j] >> i & 1)
        d += (mask >> j) & 1;
    f.nd[i] = {pc[mask] - d, d, 4 - d};
  }
  for (int h = 0; h < 1024; h++) {
    U code = 0;
    for (int i = 4; i >= 0; i--) {
      int d = 0, l = 0;
      for (int j = 0; j < 10; j++)
        if ((edge[j] >> i & 1) && (h >> j & 1)) {
          if (mask >> j & 1)
            d++;
          else
            l++;
        }
      code = code * 25 + 5 * d + l;
    }
    f.realizations[code].push_back(h);
  }
}
E pure[32];
void fillPure(const Base &b) {
  pure[0] = D[0][0][0];
  for (int i = 0; i < 5; i++) {
    pure[1 << i] = D[1][0][0];
    pure[31 ^ (1 << i)] = D[4][b.u[i]][4 * rev];
  }
  for (int j = 0; j < 10; j++) {
    pure[edge[j]] = D[2][(graph >> j & 1) + 2 * (b.e >> j & 1)][0];
    pure[31 ^ edge[j]] =
        D[3][rev + 2 * (b.t >> j & 1)][(triType >> j & 1) ? 3 : nontri];
  }
  pure[31] = D[5][b.b][0];
}
// The vertex i represents the five-set missing blue point i. Collect its known
// pure terms and the red terms of ranks one and two.
V getTargets(const Base &b, int type) {
  V v;
  for (int i = 0; i < 5; i++) {
    E q = D[1][1][0] * (-1);
    for (int j = 0; j < 5; j++)
      if (j != i)
        q = q + D[2][pairValue(type, j)][1];
    for (int l = 0; l < 31; l++)
      if (!(l >> i & 1))
        q = q + pure[l] * ((pc[l] & 1) ? -1 : 1);
    v[i] = tag(q);
  }
  return v;
}
constexpr U ones = 0x1111111111111111ULL;
// Add independent four-bit lanes modulo seven. The inputs are residues 0..6, so
// no carry reaches another lane.
U add(U a, U b) {
  U s = a + b;
  return s - 7 * (((s + ones) & (8 * ones)) >> 3);
}
U neg(U v) { return add(7 * ones - v, 0); }
struct Vector {
  U f = 0, g = 0;
};
Vector operator+(Vector a, Vector b) { return {add(a.f, b.f), add(a.g, b.g)}; }
Vector minusvec(Vector a) { return {neg(a.f), neg(a.g)}; }
vector<Vector> vals[3];
void pack(Vector &v, int i, E c) {
  v.f |= U(mod(c.p, 7)) << (4 * i);
  v.g |= U(mod(c.q, 7)) << (4 * i);
}
void mob(E *v) {
  for (int j = 1; j <= 16; j *= 2)
    for (int m = 0; m <= 31; m++)
      if (m & j)
        v[m] = v[m] - v[m - j];
}
// For each red extension retain the cubic coefficients of its row for P and Q.
// These suffice for the final rejection.
void record(int type, int h, int *w) {
  E z[32]{};
  z[0] = D[1][1][0];
  for (int i = 0; i < 5; i++)
    z[1 << i] = D[2][pairValue(type, i)][1];
  for (int j = 0; j < 10; j++) {
    z[edge[j]] = D[3][1 + 2 * (h >> j & 1)][(mixedMask(type) >> j & 1) ? 3 : 2];
    z[31 ^ edge[j]] = D[4][w[j]][3 + rev];
  }
  mob(z);
  Vector v;
  for (int j = 0; j < 10; j++)
    pack(v, j, z[31 ^ edge[j]]);
  vals[type].push_back(v);
}
// For each blue triple T, sum the coefficients at T across five red rows. The
// target equals 3 times the pure cubic minus the two pure quartic coefficients
// through T.
Vector targetForBase() {
  E z[32];
  copy(pure, pure + 32, z);
  mob(z);
  Vector target;
  for (int i = 0; i < 10; i++) {
    E c = z[31 ^ edge[i]] * 3;
    for (int j = 0; j < 5; j++)
      if (edge[i] >> j & 1)
        c = c - z[31 ^ (1 << j)];
    pack(target, i, c);
  }
  return target;
}
void distinct(vector<Vector> &d) {
  sort(d.begin(), d.end(),
       [](Vector a, Vector b) { return tie(a.f, a.g) < tie(b.f, b.g); });
  d.erase(unique(d.begin(), d.end(),
                 [](Vector a, Vector b) { return a.f == b.f && a.g == b.g; }),
          d.end());
}
// Use any two pairs of regular rows and one extra row. Repetition is necessary.
// In case 1 the extra row belongs to the special red.
bool join(int cases) {
  auto &reg = vals[0];
  if (reg.empty())
    return false;
  vector<Vector> extra = cases == 1 ? reg : vals[1];
  if (cases > 1)
    extra.insert(extra.end(), vals[2].begin(), vals[2].end());
  if (extra.empty())
    return false;
  stats[11]++;
  Vector target = targetForBase();
  distinct(reg);
  distinct(extra);
  int n = int(reg.size());
  stats[12] = max(stats[12], uint64_t(n));
  vector<pair<U, U>> pairs;
  for (int i = 0; i < n; i++)
    for (int j = 0; j <= i; j++) {
      Vector v = reg[i] + reg[j];
      pairs.emplace_back(v.f, v.g);
    }
  sort(pairs.begin(), pairs.end());
  pairs.erase(unique(pairs.begin(), pairs.end()), pairs.end());
  for (auto k : extra) {
    Vector v = target + minusvec(k);
    for (auto p : pairs) {
      Vector s = v + minusvec({p.first, p.second});
      if (binary_search(pairs.begin(), pairs.end(), make_pair(s.f, s.g)))
        return true;
    }
  }
  return false;
}
struct Search {
  const Base &b;
  const Rec &r;
  const V &target;
  int type;
  W left, ax;
  int im[5];
  W colors[5];
  int chosen[10];
  const vector<int> *graphs;
  // Match the incident color counts on both ends of every edge.
  void realize(int index) {
    if (index == 10) {
      for (int h : *graphs) {
        stats[10]++;
        record(type, h, chosen);
      }
      return;
    }
    int i = 0, j = 4;
    while (!(edge[index] >> i & 1))
      i++;
    while (!(edge[index] >> j & 1))
      j--;
    for (int k = 0; k < 5; k++)
      if (colors[i][k] && colors[j][k]) {
        --colors[i][k];
        --colors[j][k];
        chosen[index] = k;
        realize(index + 1);
        ++colors[i][k];
        ++colors[j][k];
      }
  }
  // Choose incident-color multisets in descending vertex order. At vertex zero
  // the remaining multiset and the two remaining degrees are forced.
  void extend(int v, int tot0, int tot2, U code) {
    Node cur = info[type].nd[v];
    if (!v) {
      int i = r.m0 - tot0, j = r.m2 - tot2;
      if (tot0 > cur.d0 || tot2 > cur.d2 || i < 0 || j < 0 || i > cur.n ||
          j > 6 - cur.n)
        return;
      int a = 0;
      while (a < 6 && !ax[a])
        a++;
      if (a == 6)
        throw logic_error("quintet");
      E q{};
      int odd = 0;
      for (int k = 0; k < 5; k++) {
        if (left[k] > W4[r.iw].c[k])
          return;
        q = q + D[4][k][3 + rev] * left[k];
        odd += left[k] * (k & 1);
      }
      E h = D[5][a][odd + b.u[0] % 2] - q + mixed(cur.n, i, 6 - cur.n, j);
      if (tag(h) != target[0])
        return;
      stats[8]++;
      auto &db = info[type].realizations;
      auto it = db.find(code * 25 + 5 * tot0 + tot2);
      if (it == db.end())
        return;
      stats[9]++;
      graphs = &it->second;
      colors[0] = left;
      for (int k = 1; k < 5; k++)
        colors[k] = M4[im[k]].c;
      realize(0);
      return;
    }
    for (auto c : lists[cur.n][b.u[v] % 2][target[v]]) {
      if (!ax[c.a])
        continue;
      int d = r.m0 - c.i, h = r.m2 - c.j;
      if (d < 0 || d > cur.d0 || h < 0 || h > cur.d2 || tot0 < d || tot2 < h ||
          tot0 + tot2 - d - h > 4 * v)
        continue;
      const auto &w = M4[c.im].c;
      bool ok = true;
      for (int k = 0; k < 5; k++)
        if (w[k] > left[k] || w[k] > W4[r.iw].c[k])
          ok = false;
      if (!ok)
        continue;
      stats[8 - v]++;
      for (int k = 0; k < 5; k++)
        left[k] -= w[k];
      --ax[c.a];
      im[v] = c.im;
      extend(v - 1, tot0 - d, tot2 - h, 25 * code + 5 * d + h);
      ++ax[c.a];
      for (int k = 0; k < 5; k++)
        left[k] += w[k];
    }
  }
  void run() {
    left = W4[r.iw].c;
    for (auto &v : left)
      v *= 2;
    ax = A5[r.ia].c;
    extend(4, 2 * r.m0, 2 * r.m2, 0);
  }
};
// Arguments: case (0 to 3), zero-based worker index, positive worker count. See
// cross.md for the exact partition and output columns.
int main(int argc, char **argv) {
  if (argc != 4)
    return 2;
  int setting = atoi(argv[1]), first = atoi(argv[2]), step = atoi(argv[3]);
  if (setting < 0 || setting > 3 || step < 1 || first < 0 || first >= step)
    return 2;
  rev = setting / 2;
  setting %= 2;
  start();
  makeLocal();
  Scenario current = scenarios[setting];
  graph = current.e;
  inner = current.miss;
  triType = current.t;
  nontri = setting ? 2 : 1;
  automorphisms();
  generateBases();
  int cases = setting ? 3 : 1;
  for (int k = 0; k < cases; k++)
    prepareGraphs(k);
  for (int i = first; i < int(groups.size()); i += step) {
    Group &g = groups[i];
    for (int k = 0; k < cases; k++)
      generateRows(g, k);
    for (auto &b : g.bases) {
      fillPure(b);
      for (int k = 0; k < cases; k++) {
        vals[k].clear();
        if (k > 0 && vals[0].empty())
          continue;
        V tar = getTargets(b, k);
        for (auto &r : g.rr[k]) {
          stats[3]++;
          Search s{b, r, tar, k};
          s.run();
        }
        stats[14 + k % 2] += vals[k].size();
      }
      if (join(cases))
        stats[13]++;
    }
  }
  for (auto x : stats)
    cout << x << " ";
  cout << endl;
}
