"""Necessary conditions for three pair errors, all with y=1, at five reds."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from itertools import combinations_with_replacement as cwr
import json
from pathlib import Path
from ranks import check
from same import matrix, marked
import ranges
import red8 as r

def bits(k):
    return sorted((sum((1 << v for v in a)) for a in combinations(range(6), k)))

def rep():
    t = bits(3)
    H = 7
    swaps = [tuple((sum((1 << p[i] for i in range(6) if x >> i & 1)) for x in range(64))) for p in permutations(range(6)) if max(p[:3]) == 2]
    for n, h in [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2)]:
        L = 3 - h
        T = h + n - 1
        known = set()
        for l in combinations(t[1:], L):
            for a in combinations([x for x in t[1:] if x not in l], T):
                for E in bits(2):
                    pat = (E,) + l + a
                    if pat in known:
                        continue
                    for p in swaps:
                        known.add((p[E],) + tuple(sorted((p[j] for j in l))) + tuple(sorted((p[j] for j in a))))
                    yield (n, h, E, H, l, a)

def blue1():
    A, b, m, V, K = matrix((1, 5, 5), (0, 1, 0))
    K += [[int(s == (1, 0, 1) and x == 2 and (y == 1)) for s, x, y in V]]
    K += [[int(s == (1, 0, 2) and (x, y) == z) for s, x, y in V] for z in ((1, 0), (1, 6), (3, 2))]
    K += [[int(s == S and (x, y) == z) for s, x, y in V] for S in [(1, 2, 0), (1, 1, 1)] for z in ((0, 1), (1, 4))]
    return (A, b, m, V, K)

def choices(w):
    W, U = (w[26], w[24])
    for e in [0, 1]:
        for l in range(4 - w[18]):
            for h in range(2):
                for t in range(10 - w[22]):
                    c = l + h + t
                    if c > 3 + w[17]:
                        continue
                    R = 35 + 10 * l + 7 * t - 11 * h
                    for a in range(c % 3, min(10, W) + 1, 3):
                        for d in range(2 * c % 3, min(25, 9 + W) + 1, 3):
                            z = 2 * a + 50 - 2 * d - R + 45 * e
                            if z < 0 or z % 3:
                                continue
                            z //= 3
                            for u in range(max(0, z - d), min(U, 10 - a, z) + 1):
                                if 10 - a - u > 60 - W - U or z - u > 25 - U or d - z + u > 9 + W - 25 + U or (25 - d > 66 - W):
                                    continue
                                yield (w + (e, l, h, t, u, a, z - u, 25 - d))
pairs = tuple(combinations(range(6), 2))

@lru_cache(None)
def degs(c):
    X = defaultdict(list)
    for L in combinations(range(15), c):
        U = tuple((int(j in L) for j in range(15)))
        Y = tuple((sum((U[k] for k, e in enumerate(pairs) if i in e)) for i in range(6)))
        X[Y].append(U)
    return X

@lru_cache(None)
def low(Q, L):
    a = sum(L)
    if a % 2 or min(L) < 0 or 2 * max(L) > a:
        return False
    if not a:
        return True
    i = max(range(6), key=L.__getitem__)
    jmax = max(((Q[k], L[v], k, u + v - i) for k, (u, v) in enumerate(pairs) if i == u or i == v), default=None)
    n, _, k, j = jmax
    if not n:
        return False
    R = Q[:k] + (0,) + Q[k + 1:]
    for t in range(min(n, L[i], L[j]), -1, -1):
        if low(R, tuple((w - t * int(v == i or v == j) for v, w in enumerate(L)))):
            return True
    return False

@lru_cache(None)
def graphs(a):
    return set((tuple(sorted((sum((i in e for e in L)) % 3 for i in range(5)))) for L in combinations(tuple(combinations(range(5), 2)), a)))

@lru_cache(None)
def degree_sets(n):
    return [(u, tuple(sorted((t % 3 for t in u)))) for u in cwr(range(6), 5) if sum(u) == n]

@lru_cache(None)
def feasible(a, d):
    n = sum(d)
    for u, p in degree_sets(n):
        if p not in graphs(a):
            continue
        if all((sum(d[:i]) <= sum((min(t, i) for t in u)) for i in range(1, 6))):
            return True
    return False
RP = tuple(combinations(range(5), 2))

def deg(x):
    return tuple((sum((a for a, e in zip(x, RP) if i in e)) for i in range(5)))

@lru_cache(None)
def target(n, W):
    base = tuple((int(n and max(e) < 3) for e in RP))
    seen = set()
    maps = [tuple((RP.index(tuple(sorted((p[i], p[j])))) for i, j in RP)) for p in permutations(range(5)) if not n or max(p[:3]) == 2]
    out = []
    for mult in cwr(range(10), W // 3 - n):
        z = tuple((t + 3 * mult.count(i) for i, t in enumerate(base)))
        if max(z) > 6 or z in seen:
            continue
        out.append(z)
        for p in maps:
            seen.add(tuple((z[i] for i in p)))
    return out

@lru_cache(None)
def valid(v, d):
    p = tuple(sorted((t % 3 for t in deg(v))))
    return any((u == p and all((sum(d[:j]) <= sum((min(j, x) for x in r)) for j in range(1, 6))) for r, u in degree_sets(sum(d))))

def graphsR(R, r):
    if not R:
        if not any(r):
            yield ()
        return
    i, a, d = R[0]
    req = [j for j, t in enumerate(r) if t == len(R)]
    aux = [j for j, t in enumerate(r) if 0 < t < len(R)]
    if len(req) > a:
        return
    for z in combinations(aux, a - len(req)):
        v = tuple((int(j in req or j in z) for j in range(10)))
        if valid(v, d):
            for tail in graphsR(R[1:], tuple((x - y for x, y in zip(r, v)))):
                yield (((i, v),) + tail)

def erows(n, W, O):
    R = tuple(sorted(((i, a, d) for i, (a, _, _, d) in enumerate(O)), key=lambda x: x[1]))
    for t in target(n, W):
        for a in graphsR(R, t):
            yield tuple((u for i, u in sorted(a)))

@lru_cache(None)
def dig(d):
    return tuple((sum((1 << j for j in c)) for c in combinations(range(5), d)))

def allblue(b, RR):
    R = [list(deg(z)) for z in RR]
    todo = [i for i, t in enumerate(b) if t not in [0, 5]]
    Q = [31 if t == 5 else 0 for t in b]
    for j, m in enumerate(Q):
        if m:
            for v in pairs[j]:
                for u in range(5):
                    R[v][u] -= 1

    def visit(J):
        if not J:
            if all((t % 3 == 0 for a in R for t in a)):
                yield tuple(Q)
            return
        cnt = tuple((sum((i in pairs[j] for j in J)) for i in range(6)))
        if any((x % 3 > cnt[i] for i, a in enumerate(R) for x in a)):
            return
        j = min(J, key=lambda j: min((cnt[v] for v in pairs[j])))
        x, y = pairs[j]
        for m in dig(b[j]):
            if any(((t - (m >> i & 1)) % 3 >= cnt[v] for v in (x, y) for i, t in enumerate(R[v]))):
                continue
            Q[j] = m
            for v in (x, y):
                for i in range(5):
                    R[v][i] -= m >> i & 1
            yield from visit([u for u in J if u != j])
            for v in (x, y):
                for i in range(5):
                    R[v][i] += m >> i & 1
    yield from visit(todo)

def end():
    A, b, m, V, K = marked((2, 5, 4), (0, 1, 0), 0, [(0, 0)])
    K += [[int(sum(s) == 3 and s[0] == 1 and (s[1] == i) and (x == j)) for s, x, y in V] for i in (1, 2) for j in (0, 1)]
    return (A, b, m, V, K)

def Zmark():
    A, b, m, V, K = marked((2, 5, 1, 3), (0, 1, 0, 0), 0, [(0, 0)])
    K += [[int(sum(s) == 3 and s[0] == 1 and (s[1] == i) and (x == j)) for s, x, y in V] for i in (1, 2) for j in (0, 1)]
    K += [[int(sum(s) == 3 and s[2] == 1 and (s[1] == i) and (x == j)) for s, x, y in V] for i in (1, 2) for j in (0, 1)]
    K += [[int(s == (2, 0, 1, 0) and (x, y) == z) for s, x, y in V] for z in [(1, 6), (1, 0), (3, 2)]]
    K += [[int(s == (1, 1, 1, 0) and x == 1) for s, x, y in V]]
    return (A, b, m, V, K)

@lru_cache(None)
def realizable(b, counts):
    # W=6. The sole even all-red triple uses the first three reds if present.
    n, a = counts
    columns = [tuple(sorted((b[j] for j, e in enumerate(pairs) if i in e), reverse=True))
               for i in range(6)]
    aux = [(v, None, None, d) for v, d in zip(a, columns)]
    return any(next(allblue(b, e), None) is not None for e in erows(n, 6, aux))


def compatible(q, p, S):
    n, h, E, H, L, T = p
    W, U = q[26], q[24]
    d = tuple(sum(t >> i & 1 and t >> j & 1 for t in (H,) + L + T) % 3
              for i, j in pairs)
    X = []
    for i in range(6):
        bit = 1 << i
        signature = (int(bool(E & bit)), sum(bool(t & bit) for t in L),
                     int(bool(H & bit)), sum(bool(t & bit) for t in T))
        d0 = sum(d[k] for k, e in enumerate(pairs) if i in e)
        Y = defaultdict(list)
        for u, a, y, v in S[signature]:
            if 25-v >= d0 and a <= W//3 + 2*n:
                check((25-v-d0)%3==0)
                Y[(25-v-d0)//3].append((a, u, y))
        if not Y:
            return
        X.append(Y)
    graph = degs((9 + W - sum(d)) // 3)
    for g in product(*X):
        if g not in graph:
            continue
        groups = [X[j][g[j]] for j in range(6)]
        if any(not sum(min(u[k] for u in R) for R in groups) <= goal <=
               sum(max(u[k] for u in R) for R in groups)
               for k, goal in enumerate((W, U))):
            continue
        for m in graph[g]:
            b = tuple(a+3*c for a,c in zip(d,m))
            F = [tuple(sorted((b[j] for j,e in enumerate(pairs) if i in e),reverse=True))
                 for i in range(6)]
            Y = [[u for u in groups[j] if feasible(u[0], F[j])] for j in range(6)]
            if not all(Y):
                continue
            def rec(i, w, u, O):
                if i == 6:
                    if w or u or not low(b,tuple(t[2] for t in O)):
                        return
                    check(W == 6)
                    if realizable(b,(n,tuple(t[0] for t in O))):
                        yield q, p, b, O
                    return
                for a, t, y in Y[i]:
                    if w >= a and u >= t:
                        yield from rec(i+1, w-a, u-t, O+((a,t,y),))
            yield from rec(0, W, U, ())


def last(C):
    groups = []
    for q, p, b, O in C:
        check(p == (1,2,3,7,(11,),(19,35)) and b[0]==4)
        a,u,v = (sum(t[j] for t in O[:2]) for j in range(3))
        total = sum(b[j] for j,e in enumerate(pairs) if min(e)<2<=max(e))
        for i in range(5):
            if v < 2*i or v-i > 6:
                continue
            w = q+(1,0)+(0,1,1,0,0,2,0)+(i,0,1,4-i,0,0)+(v-2*i,40-total,u,a)
            groups.append((w,b,O))
    good = set(r.screen('edge', end(), sorted({w for w,b,O in groups})))
    final = []
    for w,b,O in groups:
        if w not in good:
            continue
        Z = []
        for j in range(2,6):
            a,u,y = O[j]
            d = sum(b[k] for k,e in enumerate(pairs) if j in e)
            f = sum(b[k] for k,e in enumerate(pairs) if j in e and min(e)<2)
            Z.append(w+(y,25-d,u,a,int(j==2),int(j==3),int(j>=4),10-f))
        final.append(Z)
    good = set(r.screen('third', Zmark(), sorted({z for Z in final for z in Z})))
    check(not any(all(z in good for z in Z) for Z in final))


def main():
    Q = [q for q in ranges.verify() if q[26]==6 or q[18]==2 and
         (q[17],q[26]) in ((1,12),(0,21))]
    S = defaultdict(lambda: defaultdict(list))
    H = defaultdict(list)
    for w in r.screen('star',blue1(),[w for q in Q for w in choices(q)]):
        S[w[:30]][w[30:34]].append(w[34:])
    for p in rep():
        H[p[:2]].append(p)
    C = []
    for q in sorted(Q):
        U = [u for p in H[q[17],q[18]] for u in compatible(q,p,S[q])]
        print(q[17],q[18],q[26],q[24],len(U))
        C.extend(U)
        low.cache_clear()
    last(C)


if __name__ == '__main__':
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    main()
    print('All checks passed.')
