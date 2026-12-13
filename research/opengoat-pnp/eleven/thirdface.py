"""Verify the three-pair branch having only complementary exponents one."""
import json
from collections import defaultdict
from itertools import product
from pathlib import Path
import subprocess
import sys

from ranks import check
from same import matrix
from parity import bound, dot
import links as L


def divisions():
    L.r.DATA.update(json.loads(Path(L.__file__).with_suffix('.json').read_bytes()))
    L.main()
    Q = sorted(L.ranges.verify())
    check(len(Q) == 19)
    return [q for q in Q if not (q[26] == 6 or q[18] == 2 and
            (q[17], q[26]) in ((1, 12), (0, 21)))]


def possible(q, p, S):
    n, l, E, H, L0, T = p
    W, U = q[26], q[24]
    edges = L.pairs
    d = tuple(sum(t >> i & 1 and t >> j & 1 for t in (H,)+L0+T) % 3
              for i, j in edges)
    X = []
    for i in range(6):
        bit = 1 << i
        signature = (int(bool(E & bit)), sum(bool(t & bit) for t in L0),
                     int(bool(H & bit)), sum(bool(t & bit) for t in T))
        d0 = sum(d[k] for k,e in enumerate(edges) if i in e)
        Y = defaultdict(list)
        for u, a, y, v in S[signature]:
            if 25-v >= d0 and a <= W//3 + 2*n:
                check((25-v-d0)%3 == 0)
                Y[(25-v-d0)//3].append((a,u,y))
        if not Y:
            return False
        X.append(Y)
    graph = L.degs((9+W-sum(d))//3)
    for g in product(*X):
        if g not in graph:
            continue
        groups = [X[j][g[j]] for j in range(6)]
        if any(not sum(min(u[k] for u in R) for R in groups) <= goal <=
               sum(max(u[k] for u in R) for R in groups)
               for k, goal in enumerate((W,U))):
            continue
        for m in graph[g]:
            b = tuple(a+3*c for a,c in zip(d,m))
            F = [tuple(sorted((b[j] for j,e in enumerate(edges) if i in e), reverse=True))
                 for i in range(6)]
            Y = [[u for u in groups[j] if L.feasible(u[0],F[j])] for j in range(6)]
            if not all(Y):
                continue
            def rec(i, w, u, z):
                if i == 6:
                    return w == u == 0 and L.low(b,z)
                return any(w >= a and u >= t and rec(i+1,w-a,u-t,z+(y,))
                           for a,t,y in Y[i])
            if rec(0,W,U,()):
                return True
    return False


def patterns(Q, weights):
    L.r.DATA['more'] = weights
    S = defaultdict(lambda: defaultdict(list))
    Z = [w for q in Q for w in L.choices(q)]
    for w in L.r.screen('more',L.blue1(),Z):
        S[w[:30]][w[30:34]].append(w[34:])
    H = defaultdict(list)
    for p in L.rep():
        H[p[:2]].append(p)
    masks = defaultdict(int)
    for j,q in enumerate(Q):
        for p in H[q[17],q[18]]:
            if possible(q,p,S[q]):
                masks[p] |= 1 << j
        L.low.cache_clear()
    return masks


def system(d):
    A,b,m,V,K = matrix((d,5,6-d),(0,1,0))
    ids = [j for j,(s,x,y) in enumerate(V) if sum(s)>=2 and
           (s[1]==0 or s==(0,5,0))]
    K += [[int(i==j) for i in range(len(V))] for j in ids]
    return (A,b,m,V,K), [V[j] for j in ids]


def cuts(Q,d,block):
    (A,b,m,V,K), ids = system(d)
    for sparse in block:
        w = [0]*(len(A)+len(K))
        for i,a in sparse:
            check(type(i) is int and type(a) is int and 0<=i<len(w) and w[i]==0 and a)
            w[i] = a
        z = bound(K+A,[0]*len(K)+b,m+len(K),w,[0]*len(V))
        offsets = [z+dot(w[:30],q) for q in Q]
        t = dict(zip(ids,w[30:len(K)],strict=True))
        coeff = []
        for k in range(7):
            for x in range(k+1):
                for y in range(12-k):
                    if (x+y)%2 == 0:
                        continue
                    for i in range(3):
                        key = ((i,0,k-i),x,y) if k<6 else ((0,5,0),y,x)
                        coeff.append(t.get(key,0))
        check(len(coeff)==112*3)
        check(max(map(abs,offsets))+57*max(map(abs,coeff)) < 2**63)
        yield d,*offsets,*coeff


def prepare():
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    Q = divisions()
    P = patterns(Q,data['stars'])
    check(len(Q)==13 and len(P)==120)
    W = [w for d in (1,2) for w in cuts(Q,d,data[str(d)])]
    yield len(W),len(P)
    yield from W
    for (n,l,E,H,L0,T),bits in P.items():
        yield bits,n,l,E,H,*L0,*T


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit("Provide the path of the compiled thirdface program")
    lines = [' '.join(map(str,w)) for w in prepare()]
    subprocess.run([str(Path(sys.argv[1]).resolve())],
                   input='\n'.join(lines)+'\n',text=True,check=True)
