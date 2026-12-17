"""Check the minimum triple parity distance when three pairs are wrong."""
import json
from pathlib import Path
from itertools import combinations_with_replacement, permutations
import ranks as r
import parity as p
import red8
from same import matrix
from ranks import check
from itertools import combinations, product
from collections import defaultdict
from functools import cache

def pairs(k):
    return list(combinations(range(k), 2))
R, B = (pairs(5), pairs(6))

@cache
def costs(k, n):
    S = list(combinations(range(k), 3))
    P = pairs(k)
    I = [[j for j, e in enumerate(P) if set(e) <= set(s)] for s in S]
    c = [0] * len(P)
    V = set()

    def go(j, d):
        if d == 0:
            V.add(tuple((t % 3 for t in c)))
            return
        for i in range(j, len(S) + 1 - d):
            for l in I[i]:
                c[l] += 1
            go(i + 1, d - 1)
            for l in I[i]:
                c[l] -= 1
    go(0, n)
    return V

def graphs():
    H = defaultdict(list)
    for mask in range(1 << 10):
        z = tuple((mask >> i & 1 for i in range(10)))
        deg = tuple((sum((b for e, b in zip(R, z) if i in e)) % 3 for i in range(5)))
        H[deg].append(z)
    return H
G = graphs()

def test0(s, d):
    blue = costs(6, s)
    graphs = {6: [], 9: []}
    for u in range(1 << 15):
        if u.bit_count() not in [6, 9]:
            continue
        J = [b for i, b in enumerate(B) if u >> i & 1]
        if all((sum((v in e for e in J)) % 3 == 0 for v in range(6))):
            graphs[len(J)].append(tuple((int(e in J) for e in B)))
    for k in (6, 9):
        for g in graphs[k]:
            if d == k and g in blue:
                return True
            if d == 12 and k == 6 and any((tuple((a + b for a, b in zip(g, h))) in blue for h in graphs[6])):
                return True
    return False

def cost(k):
    S = list(combinations(range(k), 3))
    P = list(combinations(range(k), 2))
    I = [[t for t, e in enumerate(P) if set(e) <= set(s)] for s in S]
    c = [100] * (len(S) + 1)
    W = [0] * len(P)

    def go(j, n, val):
        c[n] = min(c[n], val)
        for i in range(j, len(S)):
            v = val
            for l in I[i]:
                W[l] += 1
                v += 1 - 3 * int(W[l] % 3 == 0)
            go(i + 1, n + 1, v)
            for l in I[i]:
                W[l] -= 1
    go(0, 0, 0)
    return c

def count(z):
    n = z[17] + z[20] + z[21]
    s = z[5] + z[6] + z[9] - 10 + n
    w = z[26] + z[28] + z[29]
    d = 75 - z[13] - z[15] - z[16] + w
    return (n, s, w, d)

def cases(z, a, b, h):
    n0 = z[5] + z[6] + z[9] - 10
    d0 = 75 - z[13] - z[15] - z[16]
    if abs(n0) + abs(d0) > h:
        return
    y, z1, l, r0 = z[:4]
    R = 385 - 9 * y + 33 * z1 - 3 * l + 39 * r0
    target = 5 * (260 - 6 * l + 78 * r0) + 5 * (R - 345 - 15 * 6)
    U = [(2 ** x + 2 ** y) // 3 for x, y in r.PURE + r.MIX]
    L = set()
    for i in range(11):
        s = n0 + i
        if i > h or not 0 <= s <= 20:
            continue
        for w in range(0, 61, 3):
            d = d0 + w
            if i + s + w + d <= h and w >= a[i] and (d >= b[s]):
                L.add((i, w))
    if not L:
        return
    index = {}
    for t in p.sub(z[4:11], 10):
        n = t[0] + t[3] + t[4]
        if not any((k == n for k, j in L)):
            continue
        u = target - p.dot(z[11:], U[7:]) - 3 * p.dot(t, U[:7])
        for i, w in L:
            if i == n:
                index.setdefault((u, w), []).append(t)
    if not index:
        return
    for B in p.sub(z[11:17], 60):
        w = B[2] + B[4] + B[5]
        if w % 3:
            continue
        for t in index.get((p.dot(B, U[7:]), w), []):
            yield (z + t + B)

def model(k):
    if k == -1:
        return matrix((5, 6), (1, 0))
    A, b, m, V, K = matrix((2, 5 - k, 4 + k), (int(k == 2), 1, 0))
    K += [[int(sum(s) == 2 and s[0] == 2 and (y == 7)) for s, x, y in V]]
    return (A, b, m, V, K)

def permitted(t):
    n, s, w, d = t
    if w == 0:
        check(d in [6, 9, 12])
        return test0(s, d)
    red = costs(5, n)
    maps = [[B.index(tuple(sorted((p[i], p[j])))) for i, j in B] for p in permutations(range(6))]
    seen = set()
    for a in costs(6, s):
        if sum(a) > d or (d - sum(a)) % 3:
            continue
        for X in combinations(range(15), (d - sum(a)) // 3):
            m = tuple((x + 3 * int(i in X) for i, x in enumerate(a)))
            if m in seen:
                continue
            for pi in maps:
                seen.add(tuple((m[i] for i in pi)))
            for subset in product(*(combinations(range(5), k) for k in m)):
                u = tuple((i for S in subset for i in S))
                if list(dict.fromkeys(u)) != list(range(len(set(u)))):
                    continue
                V = [G[tuple((sum((i in S for e, S in zip(B, subset) if v in e)) % 3 for i in range(5)))] for v in range(6)]
                if any((not U for U in V)):
                    continue
                L = sorted(V, key=len)
                left = [sum((min(map(sum, U)) for U in L[j:])) for j in range(7)]

                def go(k, r, u):
                    if k == 6:
                        return r == 0 and tuple((x % 3 for x in u)) in red
                    for v in L[k]:
                        if r - sum(v) >= left[k + 1] and go(k + 1, r - sum(v), tuple((a + b for a, b in zip(u, v)))):
                            return True
                    return False
                if go(0, w, (0,) * 10):
                    return True
    return False

def verify():
    red8.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    A, B = (cost(5), cost(6))
    X = []
    for index in combinations_with_replacement(range(4), 3):
        q = tuple((index.count(i) for i in range(4)))
        if q[1] + q[3] != 1:
            continue
        for z in r.inventories(q):
            if z[6] or (z[9] + z[11] + z[12]) % 3:
                continue
            X.extend(cases(q + z, A, B, 20))
    check(len(X) == 999)
    for k, n in [(-1, 156), (0, 153), (2, 47)]:
        W = X if k < 0 else [z + (1,) for z in X if z[k + 1]]
        Y = red8.screen(str(k), model(k), W)
        X = [z[:30] for z in Y] + [z for z in X if k >= 0 and (not z[k + 1])]
        check(len(X) == n)
    T = sorted({count(z) for z in X})
    check(len(T) == 10)
    for t in T:
        print(t, flush=True)
        check(not permitted(t))
    print('At least 21 triple parity changes.')
if __name__ == '__main__':
    verify()
