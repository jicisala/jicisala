// C++17 verifier for scalar populations on ten coordinates.
// This standalone program checks graph 375. The optional argument is the worker count.
#include <memory>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <atomic>

#include <string>
#include <thread>
#include <stdexcept>

using namespace std;
using i64 = long long;
constexpr int delta[3] = {3, 1, 5};
constexpr int base3[3] = {15, 11, 10};
constexpr int max4[3] = {159, 175, 167};
constexpr int min4[3] = {60, 58, 56};
int pc[1024], e[45], t[120], labels[120][3], edg[120][3];
int neigh[120][21], inc[45][8];
bool valid[3][176][120];
int minp[3][176], maxp[3][176];
int C[40][40];
// Index pairs and triples by increasing mask. Tabulate all possible
// seven-term sums of R and P on quartets above a fixed triple.
void prep() {
  for (int i = 1; i < 1024; i++) pc[i] = pc[i / 2] + i % 2;
  int ec = 0, tc = 0;
  for (int i = 1; i < 1024; i++)
    if (pc[i] == 2)
      e[ec++] = i;
    else if (pc[i] == 3)
      t[tc++] = i;
  int len[45] = {};
  for (int i = 0; i < 120; i++) {
    int n = 0;
    for (int j = 0; j < 120; j++)
      if (pc[t[i] & t[j]] == 2) neigh[i][n++] = j;
    n = 0;
    for (int j = 0; j < 10; j++)
      if (t[i] >> j & 1) labels[i][n++] = j;
    n = 0;
    for (int j = 0; j < 45; j++)
      if ((t[i] & e[j]) == e[j]) {
        edg[i][n++] = j;
        inc[j][len[j]++] = i;
      }
  }
  for (int o = 0; o < 3; o++) fill(minp[o], minp[o] + 176, 999);
  auto rec = [&](auto &self, int l, int n, int r, int p, int o) -> void {
    if (n == 7) {
      int j = (8 - o) % 3;
      valid[j][r][p] = true;
      minp[j][r] = min(minp[j][r], p);
      maxp[j][r] = max(maxp[j][r], p);
      return;
    }
    int rr[] = {8, 10, 11, 14, 17, 25}, pp[] = {8, 10, 17, 8, 17, 10};
    for (int k = l; k < 6; k++)
      self(self, k, n + 1, r + rr[k], p + pp[k], o + (pp[k] == 10));
  };
  rec(rec, 0, 0, 0, 0, 0);
  for (int i = 0; i < 40; i++) {
    C[i][0] = C[i][i] = 1;
    for (int j = 1; j < i; j++)
      C[i][j] = min(100000000, C[i - 1][j] + C[i - 1][j - 1]);
  }
}

int four[210], up4[120][7], upE[45][28], five[252], down5[252][5], t5[252][10],
    e5[252][10], up5[210][6], oppo[252];
int val4[] = {8, 10, 11, 14, 17, 25}, valP[] = {8, 10, 17, 8, 17, 10},
    val5[] = {8, 10, 12, 15, 17, 22};
struct Pattern {
  int p, mask;
  int d[6];
};
vector<Pattern> options[176];
void prepExtra() {
  int n4 = 0, n5 = 0;
  for (int i = 0; i < 1024; i++) {
    if (pc[i] == 4) four[n4++] = i;
    if (pc[i] == 5) five[n5++] = i;
  }
  for (int i = 0; i < 120; i++) {
    int n = 0;
    for (int j = 0; j < 210; j++)
      if ((four[j] & t[i]) == t[i]) up4[i][n++] = j;
  }
  for (int i = 0; i < 45; i++) {
    int n = 0;
    for (int j = 0; j < 210; j++)
      if ((four[j] & e[i]) == e[i]) upE[i][n++] = j;
  }
  for (int i = 0; i < 210; i++) {
    int n = 0;
    for (int j = 0; j < 252; j++)
      if ((four[i] & five[j]) == four[i]) up5[i][n++] = j;
  }
  for (int i = 0; i < 252; i++) {
    int n = 0;
    oppo[i] = 251 - i;
    for (int j = 0; j < 210; j++)
      if ((four[j] & five[i]) == four[j]) down5[i][n++] = j;
    n = 0;
    for (int j = 0; j < 120; j++)
      if ((t[j] & five[i]) == t[j]) t5[i][n++] = j;
    n = 0;
    for (int j = 0; j < 45; j++)
      if ((e[j] & five[i]) == e[j]) e5[i][n++] = j;
  }
  auto rec = [&](auto &self, int l, int n, int r, Pattern p) -> void {
    if (n == 7) {
      options[r].push_back(p);
      return;
    }
    for (int k = l; k < 6; k++) {
      Pattern q = p;
      q.mask |= 1 << k;
      q.d[k]++;
      q.p += valP[k];
      self(self, k, n + 1, r + val4[k], q);
    }
  };
  rec(rec, 0, 0, 0, Pattern{});
}
int lowVal(int mask, int *v) {
  int z = 100;
  for (int i = 0; i < 6; i++)
    if (mask >> i & 1) z = min(z, v[i]);
  return z;
}
int highVal(int mask, int *v) {
  int z = 0;
  for (int i = 0; i < 6; i++)
    if (mask >> i & 1) z = max(z, v[i]);
  return z;
}
// Domains of quartets and complementary pairs of five-sets.
// Bit k records the availability of the kth value in val4 or val5.
// Track counts for every nonempty subset of the first five states.
// Counts for subsets containing state 5 follow by taking complements.
using Counts = array<unsigned char, 31>;
vector<Counts> pairsBySum[701][477];
Counts tally(const Pattern &p) {
  Counts c{};
  for (int mask = 1; mask <= 31; mask++)
    for (int k = 0; k < 5; k++)
      if (mask >> k & 1) c[mask-1] += p.d[k];
  return c;
}
void makePairRows() {
  auto rec = [&](auto &self,int l,int n,int r,Pattern p)->void{
    if (n == 28) {
      pairsBySum[r][p.p].push_back(tally(p));
      return;
    }
    for (int k=l;k<6;k++) {
      Pattern q=p;
      q.d[k]++;
      q.p+=valP[k];
      self(self,k,n+1,r+val4[k],q);
    }
  };
  rec(rec,0,0,0,Pattern{});
}

struct Quartic {
  // Iterate the double-counting constraints from pairs to triples.
  bool countsOK() {
    struct Bounds {
      int l[31]={}, h[31]={};
      bool includes(const Counts &p,int mul=1) const {
        for(int k=0;k<31;k++)
          if(p[k]*mul<l[k] || p[k]*mul>h[k]) return false;
        return true;
      }
      void add(const Counts &p,int mul=1) {
        for(int k=0;k<31;k++) {
          l[k]=min(l[k],p[k]*mul);
          h[k]=max(h[k],p[k]*mul);
        }
      }
      void reset() { fill(l,l+31,100);fill(h,h+31,-1); }
    } bound[120];
    for(int i=0;i<120;i++) {
      for(int j:up4[i])for(int k=1;k<=31;k++) {
        bound[i].l[k-1]+=!(m[j]&~k);
        bound[i].h[k-1]+=!!(m[j]&k);
      }
    }
    bool repeat;
    do {
      repeat=false;
      for(int i=0;i<120;i++) {
        Bounds x;
        x.reset();
        for(auto &p:options[a[i]]) {
          if(p.p<lo[i]||p.p>hi[i]) continue;
          auto b=tally(p);
          if(bound[i].includes(b)) x.add(b);
        }
        if(x.h[0]<0)return false;
        bound[i]=x;
      }
      for(int j=0;j<45;j++) {
        int r=0;
        Bounds sum;
        for(int i:inc[j]) {
          r+=a[i];
          for(int k=0;k<31;k++) {
            sum.l[k]+=bound[i].l[k];sum.h[k]+=bound[i].h[k];
          }
        }
        if((r&1)||r<0||r>1400||pair[j]<0||pair[j]>476) return false;
        Bounds x;
        x.reset();
        for(auto &b:pairsBySum[r/2][pair[j]])
          if(sum.includes(b,2))x.add(b,2);
        if(x.h[0]<0)return false;
        for(int i:inc[j])for(int k=0;k<31;k++) {
          int &l=bound[i].l[k], &h=bound[i].h[k];
          int ll=max(l,x.l[k]-sum.h[k]+h), hh=min(h,x.h[k]-sum.l[k]+l);
          if(ll>hh)return false;
          if(ll!=l||hh!=h){repeat=true;l=ll;h=hh;}
        }
      }
    }while(repeat);
    for(int i=0;i<120;i++)for(int k=1;k<=31;k++) {
      int l=0,h=0;
      for(int j:up4[i]) {
        l+=!(m[j]&~k);
        h+=!!(m[j]&k);
      }
      if(h<bound[i].l[k-1]||l>bound[i].h[k-1]) return false;
      for(int j:up4[i]) {
        if(h==bound[i].l[k-1]&&(m[j]&k)&&!update(m[j],k)) return false;
        if(l==bound[i].h[k-1]&&(m[j]&~k)&&!update(m[j],~k)) return false;
      }
    }
    return true;
  }

  // No node limit. If all quartets have become singletons and no
  // contradiction has been found, report a possible survivor.
  bool feasible(i64 &nodes, i64 &roots, int depth=0) {
    ++nodes;
    do {
      if (!propagate() || !countsOK()) return false;
    } while (changed);
    if (depth == 0) ++roots;
    int pos=-1, n=7;
    for (int i=0;i<210;i++) {
      if (pc[m[i]]>1 && pc[m[i]]<n) {
        pos=i;
        n=pc[m[i]];
      }
    }
    if (pos<0) return true;
    for (int mask=m[pos];mask;mask&=mask-1) {
      auto child=make_unique<Quartic>(*this);
      child->m[pos]=mask&-mask;
      if (child->feasible(nodes,roots,depth+1)) return true;
    }
    return false;
  }

  int m[210], q[252], a[120], lo[120], hi[120], y[252], z[210], pair[45];
  bool changed;
  bool update(int &x, int b) {
    if (x != (x & b)) changed = true;
    x &= b;
    return x != 0;
  }
  // Intersect one sum constraint against the intervals of its terms.
  bool row(int n, int *ids, int *var, int *values, int offset, int &target,
           int *tv, int scale) {
    int lo[28], hi[28], l = offset, h = offset;
    for (int j = 0; j < n; j++) {
      int v = var[ids[j]];
      l += (lo[j] = lowVal(v, values));
      h += (hi[j] = highVal(v, values));
    }
    int mask = 0, lb = 9999, ub = -9999;
    if (tv) {
      for (int i = 0; i < 6; i++)
        if (target >> i & 1) {
          int v = scale * tv[i];
          if (l <= v && v <= h) {
            mask |= 1 << i;
            lb = min(v, lb);
            ub = max(v, ub);
          }
        }
      if (!update(target, mask)) return false;
    } else {
      lb = ub = target;
      if (l > target || h < target) return false;
    }
    for (int j = 0; j < n; j++) {
      int ok = 0;
      for (int i = 0; i < 6; i++)
        if (l - lo[j] + values[i] <= ub && h - hi[j] + values[i] >= lb)
          ok |= 1 << i;
      if (!update(var[ids[j]], ok)) return false;
    }
    return true;
  }
  // Deletion only uses necessary conditions. A surviving assignment will
  // undergo further counting tests followed by exact branching.
  bool propagate() {
    do {
      changed = false;
      for (int i = 0; i < 120; i++) {
        int l = 1000, h = 0;
        int cap[6] = {}, forced[6] = {}, ok[7] = {};
        for (int j : up4[i])
          for (int k = 0; k < 6; k++) {
            cap[k] += m[j] >> k & 1;
            forced[k] += m[j] == (1 << k);
          }
        for (auto &p : options[a[i]]) {
          if (p.p < lo[i] || p.p > hi[i]) continue;
          bool good = true;
          for (int k = 0; k < 6; k++)
            if (p.d[k] > cap[k] || p.d[k] < forced[k]) {
              good = false;
              break;
            }
          if (!good) continue;
          int f = 0, c = 0;
          for (int k = 0; k < 6; k++) {
            if (p.d[k] == forced[k]) f |= 1 << k;
            if (p.d[k] == cap[k]) c |= 1 << k;
          }
          for (int k = 0; k < 7; k++) {
            int mask = m[up4[i][k]];
            if (mask & c)
              ok[k] |= mask & c;
            else if (mask & (mask - 1))
              ok[k] |= p.mask & ~f;
            else
              ok[k] |= mask;
          }
          l = min(l, p.p);
          h = max(h, p.p);
        }
        if (l > h) return false;
        if (l != lo[i] || h != hi[i]) {
          changed = true;
          lo[i] = l;
          hi[i] = h;
        }
        for (int k = 0; k < 7; k++)
          if (!update(m[up4[i][k]], ok[k])) return false;
      }
      for (int j = 0; j < 45; j++) {
        int l = 0, h = 0;
        for (int i : inc[j]) {
          l += lo[i];
          h += hi[i];
        }
        int p = 2 * pair[j];
        if (p < l || p > h) return false;
        for (int i : inc[j]) {
          int a = max(lo[i], p - h + hi[i]), b = min(hi[i], p - l + lo[i]);
          if (a > b) return false;
          if (a != lo[i] || b != hi[i]) {
            lo[i] = a;
            hi[i] = b;
            changed = true;
          }
        }
        if (!row(28, upE[j], m, valP, 0, pair[j], nullptr, 0)) return false;
      }
      for (int i = 0; i < 252; i++) {
        if (!row(5, down5[i], m, val4, y[i], q[i], val5, 1)) return false;
        if (!update(q[oppo[i]], q[i])) return false;
      }
      for (int i = 0; i < 210; i++) {
        if (!row(6, up5[i], q, val5, -z[i], m[i], val4, 2)) return false;
      }
    } while (changed);
    return true;
  }
};

struct Plan {
  int s[3];
};
// The exceptional graph, in increasing vertex order.
constexpr int graph[10]={930,961,384,640,992,17,18,31,535,283};
constexpr int perms[8][10]={
 {0,1,2,3,4,5,6,7,8,9},{0,1,3,2,4,5,6,7,9,8},
 {1,0,2,3,4,6,5,7,8,9},{1,0,3,2,4,6,5,7,9,8},
 {8,9,5,6,7,2,3,4,0,1},{8,9,6,5,7,2,3,4,1,0},
 {9,8,5,6,7,3,2,4,0,1},{9,8,6,5,7,3,2,4,1,0}};
int action[8][120];

atomic<long long> taskIndex{0};
int workers;
void checkGroup(){
 for(int a=0;a<8;a++){
  int used=0;
  auto change=[&](int s){int u=0;for(int i=0;i<10;i++)if(s>>i&1)u|=1<<perms[a][i];return u;};
  for(int i=0;i<10;i++){
   used|=1<<perms[a][i];
   if(change(graph[i])!=graph[perms[a][i]])throw logic_error("graph action");
  }
  if(used!=1023||(change(31)!=31&&change(31)!=992))throw logic_error("color action");
  for(int i=0;i<120;i++)action[a][i]=int(find(t,t+120,change(t[i]))-t);
 }
}
struct Search {
  int g[10], id, rev;
  long long planindex=0;
  int stabilizer=0;
  bool canonicalPlan(){
    stabilizer=0;
    for(int a=1;a<8;a++){
      int i=0;
      for(;i<30;i++){
        int x=need[i/3][i%3],y=need[perms[a][i/3]][i%3];
        if(y<x)return false;
        if(y>x)break;
      }
      if(i==30)stabilizer|=1<<a;
    }
    return true;
  }
  bool least()const{
    for(int a=1;a<8;a++)if(stabilizer>>a&1){
      for(int j=0;j<120;j++){
        int x=sel[j],y=sel[action[a][j]];
        if(y<x)return false;
        if(y>x)break;
      }
    }
    return true;
  }
  int R2[45], P2[45], Q2[45], o[120], R0[120], P0[120], a4[120], lo[120],
      hi[120];
  int rem[10], goal[3], work[120], sel[120], count[3];
  int frozen[3], need[10][3], L, W;
  int nplan[10];
  Plan opts[10][1369];
  i64 tested = 0, roots = 0, qnodes = 0;
  i64 calls = 0, leaves = 0, through = 0, plans = 0;

  // Fix a possible reversed pair. Derive scalar triple budgets and
  // lower and upper bounds on quartets and five-sets through each triple.
  bool setup(int r) {
    rev = r;
    int r2 = 0, p2 = 0;
    fill(count, count + 3, 0);
    for (int j = 0; j < 45; j++) {
      int s = e[j], h = pc[(s & -s) - 1], d = pc[g[h] & s];
      if (r == j && (d || pc[31 & s] == 1)) return false;
      R2[j] = j == r ? 45 : d ? (pc[31 & s] == 1 ? 12 : 24) : 15;
      P2[j] = 5 - d;
      Q2[j] = 3 * R2[j] - P2[j];
      r2 += R2[j];
      p2 += P2[j];
    }
    L = (60 + 5 * (p2 - 200) + 3 * r2 - p2 - 1600) / 3;
    if (L > 120) return false;
    for (int j = 0; j < 10; j++) {
      rem[j] = -90 + (r2 - 600);
      for (int k = 0; k < 45; k++)
        if (e[k] >> j & 1) rem[j] += 4 * R2[k];
    }
    for (int i = 0; i < 120; i++) {
      int v = 0;
      for (int j : edg[i]) v += 5 - P2[j];
      o[i] = v % 3;
      count[o[i]]++;
      R0[i] = base3[o[i]];
      P0[i] = o[i] == 2 ? 6 : 9;
      for (int j : labels[i]) rem[j] -= R0[i];
    }
    W = 0;
    for (int j = 0; j < 10; j++) {
      if (rem[j] < 0 || rem[j] % 3) return false;
      rem[j] /= 3;
      W += rem[j];
    }
    if (W % 3) return false;
    W /= 3;
    for (int i = 0; i < 120; i++) {
      int d = W, b = 0, D;
      for (int j : labels[i]) d -= rem[j];
      D = 3 * d;
      for (int j = 0; j < 120; j++)
        if (!(t[j] & t[i])) D += R0[j];
      for (int j = 0; j < 45; j++)
        if (!(e[j] & t[i])) b += R2[j];
      a4[i] = 3 * R0[i] + D - 3 * b + 494;
      int a5 = 3 * R0[i] + 3 * D - 8 * b + 1257;
      lo[i] = max(0, (min4[o[i]] - a4[i] + 2) / 3);
      hi[i] = (max4[o[i]] - a4[i]) / 3;
      if (a4[i] > max4[o[i]] || a5 > 462) return false;
      if (a5 < 168) lo[i] = max(lo[i], (168 - a5 + 8) / 9);
      // Bounds for A5 have a different coefficient on the central state.
      ub5[i] = (462 - a5) / 9;
      lb5[i] = (168 - a5 + 8) / 9;
    }
    fill(work, work + 120, 0);
    fill(sel, sel + 120, 0);
    return true;
  }
  int ub5[120], lb5[120];
  // All additions to work are nonnegative. A crossed upper bound
  // cannot recover later in a branch.
  bool allowed(int i, int x) {
    if (sel[i] || work[i] + 5 * x > hi[i] || work[i] + 3 * x > ub5[i])
      return false;
    for (int j : labels[i])
      if (rem[j] < x) return false;
    for (int j : neigh[i])
      if (work[j] + x > hi[j] || work[j] - 2 * sel[j] + x > ub5[j])
        return false;
    return true;
  }
  void add(int i, int x) {
    sel[i] += x;
    work[i] += 5 * x;
    for (int j : labels[i]) rem[j] -= x;
    for (int j : neigh[i]) work[j] += x;
  }
  int pairP[45];
  // All 120 triple values are now fixed. First use the possible sums
  // of P on the seven quartets above a triple, then run propagation.
  void finish() {
    leaves++;
    if(stabilizer&&!least())return;
    int P[120], Q[120], mn[120], mx[120];
    for (int i = 0; i < 120; i++) {
      if (work[i] < lo[i] || work[i] - 2 * sel[i] < lb5[i]) return;
      int r = a4[i] + 3 * work[i];
      assert(r >= 56 && r <= 175);
      mn[i] = minp[o[i]][r];
      mx[i] = maxp[o[i]][r];
      if (!mx[i]) return;
      P[i] = P0[i] + (sel[i] ? o[i] == 2 ? 3 : -3 : 0);
      Q[i] = 3 * (R0[i] + 3 * sel[i]) - P[i];
    }
    for (int j = 0; j < 45; j++) {
      int v = -6 * P2[j] + 6 * 48 * 8 - 10 * 64, l = 0, h = 0;
      for (int i : inc[j]) {
        v += 3 * P[i];
        l += mn[i];
        h += mx[i];
      }
      for (int i = 0; i < 120; i++)
        if (!(t[i] & e[j])) v += Q[i];
      for (int k = 0; k < 45; k++)
        if (!(e[k] & e[j])) v -= 3 * Q2[k];
      if (2 * v < l || 2 * v > h) return;
      pairP[j] = v;
    }

    bool change = true;
    while (change) {
      change = false;
      for (int j = 0; j < 45; j++) {
        int l = 0, h = 0;
        for (int i : inc[j]) {
          l += mn[i];
          h += mx[i];
        }
        int p = 2 * pairP[j];
        if (p < l || p > h) return;
        for (int i : inc[j]) {
          int a = max(mn[i], p - h + mx[i]), b = min(mx[i], p - l + mn[i]);
          int r = a4[i] + 3 * work[i];
          while (a <= b && !valid[o[i]][r][a]) a++;
          while (a <= b && !valid[o[i]][r][b]) b--;
          if (a > b) return;
          if (a != mn[i] || b != mx[i]) {
            mn[i] = a;
            mx[i] = b;
            change = true;
          }
        }
      }
    }

    Quartic zed;
    fill(zed.m, zed.m + 210, 63);
    fill(zed.q, zed.q + 252, 63);
    for (int i = 0; i < 120; i++) {
      zed.a[i] = a4[i] + 3 * work[i];
      zed.lo[i] = mn[i];
      zed.hi[i] = mx[i];
    }
    for (int j = 0; j < 45; j++) zed.pair[j] = pairP[j];
    for (int i = 0; i < 252; i++) {
      zed.y[i] = -63;
      for (int j : e5[i]) zed.y[i] += R2[j];
      for (int j : t5[i]) zed.y[i] -= R0[j] + 3 * sel[j];
    }
    for (int i = 0; i < 210; i++) {
      int a = 218;
      for (int j = 0; j < 45; j++)
        if (!(four[i] & e[j])) a -= 2 * R2[j];
      for (int j = 0; j < 120; j++)
        if (!(four[i] & t[j])) a += R0[j] + 3 * sel[j];
      zed.z[i] = a;
    }
    if (!zed.propagate()) return;
    ++tested;
    if (zed.feasible(qnodes,roots)) ++through;
  }

  int pairBase[45], room[45];
  int gain[3] = {21, 3, 51};
  bool fits(int i, int k) {
    if (!allowed(i, delta[k])) return false;
    for (int j : edg[i])
      if (room[j] < gain[k]) return false;
    return true;
  }
  bool freeT(int i) {
    int k = o[i];
    if (frozen[k] & t[i]) return false;
    for (int j : labels[i])
      if (!need[j][k]) return false;
    return fits(i, k);
  }
  // Choose exactly q eligible triples through the selected vertex.
  void pick(int *list, int n, int k, int q, int leftN) {
    if (q == 0) {
      assign(leftN);
      return;
    }
    for (int j = 0; j <= n - q; j++) {
      int i = list[j];
      bool ok = true;
      for (int v : labels[i])
        if (need[v][k] <= 0) ok = false;
      if (!ok || !fits(i, k)) continue;
      for (int v : labels[i]) need[v][k]--;
      add(i, delta[k]);
      for (int j : edg[i]) room[j] -= gain[k];
      pick(list + j + 1, n - j - 1, k, q - 1, leftN);
      add(i, -delta[k]);
      for (int j : edg[i]) room[j] += gain[k];
      for (int v : labels[i]) need[v][k]++;
    }
  }
  // Branch on the vertex and type with the fewest combinations.
  void assign(int N) {
    calls++;
    if (!N) {
      finish();
      return;
    }
    int avail[10][3] = {}, list[10][3][36];
    for (int i = 0; i < 120; i++)
      if (freeT(i))
        for (int v : labels[i]) list[v][o[i]][avail[v][o[i]]++] = i;
    int cost = 1000000000, vv = -1, kk = -1;
    for (int v = 0; v < 10; v++)
      for (int k = 0; k < 3; k++)
        if (need[v][k]) {
          int n = avail[v][k], q = need[v][k];
          if (n < q) return;
          int z = C[n][q];
          if (z < cost) {
            cost = z;
            vv = v;
            kk = k;
          }
        }
    assert(vv >= 0);
    frozen[kk] |= 1 << vv;
    pick(list[vv][kk], avail[vv][kk], kk, need[vv][kk], N - need[vv][kk]);
    frozen[kk] ^= 1 << vv;
  }
  int order[10], lim[11][3][2];
  // Combine the separate vertex plans, subject to total incidences.
  void plansRec(int j, int *r, int N) {
    for (int k = 0; k < 3; k++)
      if (r[k] < lim[j][k][0] || r[k] > lim[j][k][1]) return;
    if (j == 10) {
      for (int i = 0; i < 45; i++) {
        int l = e[i] & -e[i], u = pc[l - 1], v = pc[e[i] - l - 1];
        room[i] = pairBase[i] - 3 * (need[u][2] - need[u][1] - need[u][0] +
                                     need[v][2] - need[v][1] - need[v][0]);
        if (room[i] < 0) return;
      }
      if(!canonicalPlan())return;
      if(planindex++!=nextPlan)return;
      plans++;
      assign(N);
      nextPlan=taskIndex++;
      return;
    }
    int v = order[j];
    for (int i = 0; i < nplan[v]; i++) {
      int s[3];
      for (int k = 0; k < 3; k++) {
        need[v][k] = opts[v][i].s[k];
        s[k] = r[k] - need[v][k];
      }
      plansRec(j + 1, s, N);
    }
  }
  // Higher states have been set. Each remaining selected triple
  // contributes 3, 1 or 5 units to each of its three vertex budgets.
  void low() {
    int a[10][3] = {}, b[3] = {};
    int N = 0;
    for (int i = 0; i < 120; i++)
      if (goal[o[i]] && allowed(i, delta[o[i]])) {
        b[o[i]]++;
        for (int v : labels[i]) a[v][o[i]]++;
      }
    int sum[3];
    for (int k = 0; k < 3; k++) {
      if (b[k] < goal[k]) return;
      N += goal[k];
      sum[k] = 3 * goal[k];
      frozen[k] = 0;
    }
    for (int v = 0; v < 10; v++) {
      order[v] = v;
      nplan[v] = 0;
      for (int x = max(0, goal[0] + a[v][0] - b[0]); x <= min(goal[0], a[v][0]);
           x++)
        for (int z = max(0, goal[2] + a[v][2] - b[2]);
             z <= min(goal[2], a[v][2]); z++) {
          int y = rem[v] - 3 * x - 5 * z;
          if (y < max(0, goal[1] + a[v][1] - b[1]) || y > min(goal[1], a[v][1]))
            continue;
          assert(nplan[v] < 1369);
          opts[v][nplan[v]++] = {{x, y, z}};
        }
      if (!nplan[v]) return;
    }

    int p3[120], q3[120];
    for (int i = 0; i < 120; i++) {
      p3[i] = P0[i] + (sel[i] ? o[i] == 2 ? 3 : -3 : 0);
      q3[i] = 3 * (R0[i] + 3 * sel[i]) - p3[i];
    }
    int future = 9 * (goal[0] * 3 + goal[1] + goal[2] * 5) -
                 3 * (goal[2] - goal[0] - goal[1]);
    for (int j = 0; j < 45; j++) {
      int v = -6 * P2[j] + 6 * 48 * 8 - 10 * 64, l = 0;
      for (int i : inc[j]) {
        v += 3 * p3[i];
        l += 105 + 7 * o[i];
      }
      for (int i = 0; i < 120; i++)
        if (!(t[i] & e[j])) v += q3[i];
      for (int k = 0; k < 45; k++)
        if (!(e[k] & e[j])) v -= 3 * Q2[k];
      int a = e[j] & -e[j];
      pairBase[j] =
          l / 2 - v - future + 9 * (rem[pc[a - 1]] + rem[pc[e[j] - a - 1]]);
    }
    sort(order, order + 10, [&](int a, int b) { return nplan[a] != nplan[b] ? nplan[a] < nplan[b] : a < b; });
    for (int j = 9; j >= 0; j--)
      for (int k = 0; k < 3; k++) {
        int m = 99, M = -1, v = order[j];
        for (int i = 0; i < nplan[v]; i++) {
          m = min(m, opts[v][i].s[k]);
          M = max(M, opts[v][i].s[k]);
        }
        lim[j][k][0] = lim[j + 1][k][0] + m;
        lim[j][k][1] = lim[j + 1][k][1] + M;
      }
    plansRec(0, sum, N);
  }
  long long nextPlan;
  void run() {
    copy(graph,graph+10,g);
    if(!setup(-1))throw logic_error("setup");
    nextPlan=taskIndex++;
    for(int c=5;c<=7;c++){
      goal[0]=8-3*(c-5);goal[1]=1+4*(c-5);goal[2]=c;
      low();
    }
  }
};
int main(int argc,char**argv) {
  prep();prepExtra();checkGroup();makePairRows();
  workers=argc==2?stoi(argv[1]):1;
  if(workers<1)throw invalid_argument("worker count");
  vector<Search> jobs(workers);
  vector<thread> pool;
  for(int i=0;i<workers;i++)pool.emplace_back([&,i]{jobs[i].run();});
  for(auto &th:pool)th.join();
  i64 plans=0,nodes=0,leaves=0,witnesses=0,tested=0,roots=0,qnodes=0;
  for(auto &s:jobs){
    if(s.planindex!=jobs[0].planindex)throw logic_error("plan mismatch");
    tested+=s.tested;roots+=s.roots;qnodes+=s.qnodes;
    plans+=s.plans;nodes+=s.calls;leaves+=s.leaves;witnesses+=s.through;
  }
  if(plans!=jobs[0].planindex) throw logic_error("unfinished plans");
  printf("plans %lld nodes %lld leaves %lld initial %lld\n",plans,nodes,leaves,tested);
  printf("quartet roots after propagation %lld nodes including initial %lld survivors %lld\n",
         roots,qnodes,witnesses);
  return witnesses!=0 || fflush(stdout)!=0;
}
