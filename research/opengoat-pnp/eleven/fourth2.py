# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Fourth-rank marginals with marked two-red triple (3,6)."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json
import blueeven as be
import few
from flowproof import pred, require, system

def case(index):
    data = json.loads(Path(__file__).with_name('three2.json').read_text())
    z = data[2]['remaining'][index]
    labels = be.population((2, 3))[-1]
    _, keep = be.reduced(labels)
    low = {labels[k]: v for k, v in be.known(labels, keep, z).items()}
    return low

def moments(low):
    # Sums over A joined to blue subsets of sizes 0,1,6,7,8,9.
    rows = []
    for k in (0, 1, 6, 7, 8, 9):
        row = [0, 0, 0]
        for (t, x, y), n in low.items():
            if t != ((2, k) if k <= 1 else (0, 9-k)):
                continue
            if k > 1:
                x, y = y, x
            row[0] += n*2**x
            row[1] += n*2**y
            row[2] += n*(2**(2+k-x)-2**(9-k-y))
        rows.append(row)
    target = tuple(be.dot(v, (-10, 4, 1, -4, 10, -20)) for v in zip(*rows))
    require(target == (291, 762, -99))

def partitions(n, k, total):
    if not n <= total <= n*2**k:
        return
    if k == 0:
        yield (n,)
        return
    for last in range(1+(total-n)//(2**k-1)):
        for row in partitions(n-last, k-1, total-last*2**k):
            yield row+(last,)

def marginals():
    X = defaultdict(list)
    for a in partitions(36, 4, 291):
        X[sum(a[1::2]), sum(n*2**(4-k) for k, n in enumerate(a))].append(a)
    for b in partitions(36, 7, 762):
        key = sum(b[::2]), sum(n*2**(7-k) for k, n in enumerate(b))-99
        for a in X[key]:
            yield a+b

def stars(low):
    g = few.triple_states(low)
    Z = next(i for i, (x,y,n) in enumerate(g[2]) if (x,y) == (3,6) and n == 1)
    last = tuple(int(i == Z) for i in range(len(g[2])))
    excess = (3*sum(n for x,y,n in g[0] if x%2) - sum(n for x,y,n in g[1] if not x%2))
    L,P = [sum(few.R(x,y)*n for (s,x,y),n in low.items() if sum(s)==k) for k in (1,2)]
    pool = defaultdict(list)
    for a in few.bounded(g[0],28):
        w = sum(k for (x,y,n),k in zip(g[0],a) if x%2)
        if w%3 != 1:
            continue
        r = sum(few.R(x,y)*k for (x,y,n),k in zip(g[0],a))
        pool[r].append((w,a))
    for b in few.bounded(g[1],16):
        v = sum(k for (x,y,n),k in zip(g[1],b) if not x%2)
        if v%3 != 2:
            continue
        r = sum(few.R(x,y)*k for (x,y,n),k in zip(g[1],b))
        for d,e in product(range(2),repeat=2):
            t = P+5*(100-9*d+33*e)-6*L+66-few.R(3,6)-r
            for w,a in pool[t]:
                if 0 <= 2*w-v <= excess:
                    yield (d,e,*a,*b,*last), 154+r-(88-9*d+33*e), v

def quads(margins):
    return [(x,y) for x in range(5) for y in range(8)
            if (x+y)%2 and any(m[x] and m[5+y] for m in margins)]

def inputs(index):
    low = case(index)
    moments(low)
    M = list(marginals())
    require(len(M) == 7)
    Q = quads(M)
    records = list(stars(low))
    by = defaultdict(list)
    for star, total, v in records:
        by[total,v].append(star)
    for values in combinations_with_replacement(range(len(Q)),8):
        if sum(Q[t][0]%2 for t in values)%3 != 1:
            continue
        total = sum(few.R(*Q[t]) for t in values)
        if total < 98:
            continue
        a = [Q[t][0] for t in values]
        b = [Q[t][1] for t in values]
        v = tuple(a.count(i) for i in range(5))+tuple(b.count(i) for i in range(8))
        allowed = [m for m in M if all(x<=y for x,y in zip(v,m,strict=True))]
        if not allowed:
            continue
        p = [pred(4,*Q[t]) for t in values]
        counts = {sum((3+int(i in C)-u)%3 for i,u in enumerate(p))
                  for C in combinations(range(8),5)}
        num = tuple(values.count(i) for i in range(len(Q)))
        for n in counts:
            for star in by[total,n]:
                for m in allowed:
                    yield star+m+num
    require(min(t for _,t,_ in records) >= 98)

if __name__ == '__main__':
    for j in (34, 38):
        print(j, len(list(inputs(j))))
