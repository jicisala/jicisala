// Exhaustive four-anchor check of six doubled singletons.
// Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
// C++17. See red.md for deductions from these restrictions.
#include <algorithm>
#include <array>
#include <atomic>
#include <climits>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;
using u64 = unsigned long long;
constexpr int N = 729 * 256;
int wt[64], r[7][6][7], T[7][6][7], xf[63];
constexpr int A[6] = {3, 5, 6, 9, 10, 12}, B[4] = {7, 11, 13, 14};
static_assert(INT_MAX >= 2147483647, "32-bit int required");
int id[N], masks[N];
// A four-set code records six pair exponents followed by four triples.
int code(int *h, int a, int b, int c, int d) {
    return (((((h[a + b] * 3 + h[a + c]) * 3 + h[b + c]) * 3 + h[a + d]) * 3 + h[b + d]) * 3 +
            h[c + d]) *
               256 +
           h[a + b + c] * 64 + h[a + b + d] * 16 + h[a + c + d] * 4 + h[b + c + d];
}
void decode(int t, int *h) {
    for (int i = 3; i >= 0; --i)
        h[B[i]] = t % 4, t /= 4;
    for (int i = 5; i >= 0; --i)
        h[A[i]] = t % 3, t /= 3;
}
int odd(int s, int *h) {
    int o = 0;
    for (int j = s; j; j &= j - 1)
        o += h[s ^ (j & -j)] & 1;
    return o;
}
int R(int s, int *h) { return r[wt[s]][h[s]][odd(s, h)]; }
vector<int> roots;
// Compute canonical codes and the allowed fourth exponents by cubic R.
void init() {
    for (int i = 1; i < 64; i++)
        wt[i] = 1 + wt[i & (i - 1)];
    fill(xf, xf + 63, -1);
    for (int i = 0; i < 6; i++)
        xf[1 << i] = i;
    for (int m = 0; m <= 6; ++m)
        for (int x = 0; x <= min(m, 5); ++x)
            for (int o = 0; o <= m; o++) {
                int y = (x + 4 - 2 * ((x & 1) ? m - o : o) + 18) % 6;
                r[m][x][o] = ((1 << x) - (1 << y)) / 3;
                T[m][x][o] = (1 << (m - x)) - (1 << ((10 - m - y + 6) % 6));
            }
    int h[64] = {};
    h[1] = h[2] = h[4] = h[8] = 1;
    for (int t = 0; t < N; t++) {
        decode(t, h);
        int v[4] = {1, 2, 4, 8}, lo = t;
        do {
            lo = min(lo, code(h, v[0], v[1], v[2], v[3]));
        } while (next_permutation(v, v + 4));
        id[t] = lo;
        int a = 4 * (-2) - (-5);
        for (int s : A)
            a -= R(s, h);
        for (int s : B)
            a += R(s, h);
        int o = odd(15, h);
        for (int x = 0; x <= 4; x++)
            if ((r[4][x][o] - a) % 21 == 0) {
                masks[t] |= 1 << x;
                if (t == lo)
                    roots.push_back(t * 5 + x);
            }
    }
}
struct Ext {
    int h[16], sig[6], f0, r0;
};
struct Quad {
    int bits, row[4], code[4][4];
};
Quad gate[3][36][36][3];
int firstbit[65536];
// For two outside vertices and two anchors, encode allowed pairs of
// mixed triple exponents. The final rank comparison is made during search.
void gates() {
    for (int i = 0; i < 16; i++)
        firstbit[1 << i] = i;
    int h[64] = {};
    for (int t = 0; t < N; t++) {
        decode(t, h);
        int a = h[3], u = (3 * h[5] + h[6]) * 4 + h[7], v = (3 * h[9] + h[10]) * 4 + h[11];
        Quad &q = gate[a][u][v][h[12]];
        int x = h[13], y = h[14];
        q.code[x][y] = t;
        if (masks[t])
            q.bits |= 1 << (4 * x + y), q.row[x] |= 1 << y;
    }
}
struct Search {
    int h[64]{}, base;
    vector<Ext> V;
    u64 count = 0;
    bool five(int mask) {
        int sum = 1 - 5 * 2, rr = 3 * 5 * (-2) - 4 * (-5);
        for (int s = (mask - 1) & mask; s; s = (s - 1) & mask) {
            int m = wt[s];
            if (m == 2)
                sum += 1 << h[s], rr -= 2 * R(s, h);
            if (m == 3)
                sum -= 1 << h[s], rr += R(s, h);
            if (m == 4)
                sum += 1 << h[s];
        }
        int x = xf[(sum + 630) % 63];
        if (x < 0)
            return false;
        if ((r[5][x][odd(mask, h)] - rr) % 21)
            return false;
        h[mask] = x;
        return true;
    }
    // Extend the root on bits 0..3 by bit 4 in increasing mask order.
    void grow(int s) {
        if (s == 31) {
            if (!five(s))
                return;
            Ext v;
            copy(h + 16, h + 32, v.h);
            prep(v);
            V.push_back(v);
            return;
        }
        if (wt[s] < 4) {
            for (int x = 0; x <= wt[s]; x++)
                h[s] = x, grow(s + 1);
        } else {
            int a = s & -s, b = (s - a) & -(s - a), c = s - a - b - 16;
            int k = code(h, a, b, c, 16);
            for (int z = masks[k]; z; z &= z - 1) {
                int x = xf[z & -z];
                if (5 * id[k] + x < base)
                    continue;
                h[s] = x;
                grow(s + 1);
            }
        }
    }
    // Separate contributions of this vertex to the five-set on anchor
    // bits 0,1,2 and both outside vertices.
    void prep(Ext &v) {
        for (int i = 0; i < 6; i++) {
            int a = A[i] & -A[i], b = A[i] - a;
            v.sig[i] = (3 * v.h[a] + v.h[b]) * 4 + v.h[a + b];
        }
        v.f0 = (1 << v.h[7]);
        v.r0 = 0;
        for (int i = 1; i < 7; i++) {
            if (wt[i] == 1)
                v.f0 += 1 << v.h[i], v.r0 -= 2 * R(16 + i, h);
            else
                v.f0 -= 1 << v.h[i], v.r0 += R(16 + i, h);
        }
    }
    void six() {
        int f = 5 - 6 * 4 * 2, rr = 6 * 6 * (-2) - 10 * (-5), t = 0;
        for (int s = 0; s < 63; s++) {
            int m = wt[s];
            t += ((m & 1) ? 1 : -1) * T[m][h[s]][odd(s, h)];
            if (m == 2)
                f += 3 * (1 << h[s]), rr -= 3 * R(s, h);
            if (m == 3)
                f -= 2 * (1 << h[s]), rr += R(s, h);
            if (m == 4)
                f += 1 << h[s];
        }
        int x = xf[(f + 630) % 63];
        if (x < 0)
            return;
        int o = odd(63, h), y = (x + 4 - 2 * ((x & 1) ? 6 - o : o) + 18) % 6;
        if ((r[6][x][o] - rr) % 21)
            return;
        bool strong = y <= 4 && (T[6][x][o] - t) % 63 == 0;
        h[63] = x;
        char buf[65];
        for (int s = 0; s < 64; s++)
            buf[s] = '0' + h[s];
        buf[64] = 0;
        printf("leaf %d %s\n", int(strong), buf);
        ++count;
    }
    int fc, rc;
    u64 cnt5;
    // Extend the first successful mixed five-set over the last anchor.
    void tail(const Ext &u, const Ext &v, int x, int z0, int z1, int z2, int v01, int v02, int v12,
              int x5) {
        cnt5++;
        copy(u.h, u.h + 16, h + 16);
        copy(v.h, v.h + 16, h + 32);
        h[48] = x;
        h[49] = z0;
        h[50] = z1;
        h[52] = z2;
        h[51] = v01;
        h[53] = v02;
        h[54] = v12;
        h[55] = x5;
        for (int z = 0; z < 4; z++) {
            h[56] = z;
            int p = code(h, 1, 8, 16, 32), q = code(h, 2, 8, 16, 32), m = code(h, 4, 8, 16, 32);
            for (int a = masks[p]; a; a &= a - 1) {
                h[57] = xf[a & -a];
                if (id[p] * 5 + h[57] < base)
                    continue;
                for (int b = masks[q]; b; b &= b - 1) {
                    h[58] = xf[b & -b];
                    if (id[q] * 5 + h[58] < base)
                        continue;
                    if (!five(59))
                        continue;
                    for (int c = masks[m]; c; c &= c - 1) {
                        h[60] = xf[c & -c];
                        if (id[m] * 5 + h[60] < base)
                            continue;
                        if (five(61) && five(62))
                            six();
                    }
                }
            }
        }
    }
    // Enumerate x on the outside pair, then a,b,c on that pair
    // together with anchor bits 0,1,2 respectively.
    void pairs(const Ext &u, const Ext &v) {
        const Quad *P = gate[h[3]][u.sig[0]][v.sig[0]];
        const Quad *Q = gate[h[5]][u.sig[1]][v.sig[1]];
        const Quad *M = gate[h[6]][u.sig[2]][v.sig[2]];
        int f = fc + u.f0 + v.f0, rr = rc + u.r0 + v.r0;
        int op = (u.h[7] & 1) + (v.h[7] & 1);
        for (int x = 0; x <= 2; x++) {
            if (!P[x].bits || !Q[x].bits || !M[x].bits)
                continue;
            int ff = f + (1 << x), rrx = rr - 2 * r[2][x][2];
            int j0 = (u.h[1] & 1) + (v.h[1] & 1) + (x & 1);
            int j1 = (u.h[2] & 1) + (v.h[2] & 1) + (x & 1);
            int j2 = (u.h[4] & 1) + (v.h[4] & 1) + (x & 1);
            for (int ab = P[x].bits; ab; ab &= ab - 1) {
                int pair = firstbit[ab & -ab], a = pair / 4, b = pair % 4;
                const Quad &p = P[x], &q = Q[x], &m = M[x];
                int kc = q.row[a] & m.row[b];
                if (!kc)
                    continue;
                int ip = p.code[a][b];
                int pp = 5 * id[ip];
                if (pp + 4 < base)
                    continue;
                for (; kc; kc &= kc - 1) {
                    int c = xf[kc & -kc], iq = q.code[a][c], im = m.code[b][c];
                    if (5 * id[iq] + 4 < base || 5 * id[im] + 4 < base)
                        continue;
                    int ff2 = ff - (1 << a) - (1 << b) - (1 << c);
                    int rr2 = rrx + r[3][a][j0] + r[3][b][j1] + r[3][c][j2];
                    for (int up = masks[ip]; up; up &= up - 1) {
                        int vp = xf[up & -up];
                        if (pp + vp < base)
                            continue;
                        for (int uq = masks[iq]; uq; uq &= uq - 1) {
                            int vq = xf[uq & -uq];
                            if (5 * id[iq] + vq < base)
                                continue;
                            for (int um = masks[im]; um; um &= um - 1) {
                                int vm = xf[um & -um];
                                if (5 * id[im] + vm < base)
                                    continue;
                                int x5 = xf[(ff2 + (1 << vp) + (1 << vq) + (1 << vm) + 630) % 63];
                                if (x5 < 0)
                                    continue;
                                if ((r[5][x5][op + (vp & 1) + (vq & 1) + (vm & 1)] - rr2) % 21)
                                    continue;
                                tail(u, v, x, a, b, c, vp, vq, vm, x5);
                            }
                        }
                    }
                }
            }
        }
    }
    void run(int u) {
        h[1] = h[2] = h[4] = h[8] = h[16] = h[32] = 1;
        base = u;
        decode(u / 5, h);
        h[15] = u % 5;
        V.clear();
        grow(17);
        fc = 1 - 5 * 2 + (1 << h[3]) + (1 << h[5]) + (1 << h[6]) - (1 << h[7]);
        rc = 3 * 5 * (-2) - 4 * (-5) - 2 * (R(3, h) + R(5, h) + R(6, h)) + R(7, h);
        cnt5 = count = 0;
        for (size_t i = 0; i < V.size(); i++)
            for (size_t j = i; j < V.size(); j++)
                pairs(V[i], V[j]);
        printf("%d %zu %llu %llu\n", base, V.size(), cnt5, count);
    }
};
int main(int argc, char **argv) {
    if (argc > 2)
        return 1;
    int workers = argc == 2 ? atoi(argv[1]) : 1;
    if (workers < 1 || workers > 120)
        return 1;
    init();
    gates();
    fprintf(stderr, "%zu roots\n", roots.size());
    atomic<int> idx{0};
    auto work = [&]() {
        Search s;
        for (int i = idx++; i < (int)roots.size(); i = idx++)
            s.run(roots[i]);
    };
    vector<thread> pool;
    for (int k = 0; k < workers; k++)
        pool.emplace_back(work);
    for (auto &q : pool)
        q.join();
}
