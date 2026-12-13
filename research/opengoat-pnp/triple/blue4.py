"""Check all-blue four-set labels on up to nine vertices."""
from itertools import combinations, permutations, product
from functools import cache
from math import factorial


@cache
def subs(n, k):
    return sorted(sum(1 << i for i in c) for c in combinations(range(n), k))


@cache
def valid(s, a, b):
    m = (a+b) % 3
    if (5-s)*m % 3 == 2:
        return False
    v = (6-s)*4*(a+4*b) % 7
    if s % 3 == 0:
        return v == 0
    return v in ((0,), (1,2,4), (3,5,6))[m]


@cache
def plan(n):
    # Test each set as soon as its last four-set is assigned.
    Q = subs(n, 4)
    end = [[] for _ in Q]
    for s in range(5, n+1):
        for y in subs(n, s):
            t = tuple(j for j, x in enumerate(Q) if x & y == x)
            end[t[-1]].append((s, t[:-1]))
    return end


def extend(n, h):
    end = plan(n)
    a = list(h)
    # Old degree minus the number of new edges missing the vertex.
    bound = [sum(bool(x) for x,v in zip(h, subs(n-1,4), strict=True) if v & (1 << j))
             for j in range(n-1)]
    delta = [tuple(j for j in range(n-1) if not v >> j & 1) for v in subs(n,4)]

    def gen():
        k = len(a)
        if k == len(end):
            yield tuple(a)
            return
        options = 7
        for s, t in end[k]:
            p = q = 0
            for j in t:
                if a[j] == 1:
                    p += 1
                if a[j] == 4:
                    q += 1
            options &= int(valid(s,p,q)) + 2*valid(s,p+1,q) + 4*valid(s,p,q+1)
            if not options:
                return
        if any(not bound[j] for j in delta[k]):
            options &= 1
        for i, v in enumerate((0,1,4)):
            if options >> i & 1:
                if v:
                    for j in delta[k]:
                        bound[j] -= 1
                a.append(v)
                yield from gen()
                a.pop()
                if v:
                    for j in delta[k]:
                        bound[j] += 1
    yield from gen()


@cache
def indices(n):
    return [tuple(i for i in range(n) if v >> i & 1) for v in subs(n,4)]


def label(n, h):
    # Every candidate is only permuted. Partial tie breaking affects speed.
    edges = {v:w for v,w in zip(subs(n,4), h, strict=True) if w}
    d = [tuple(sum(u == w and x >> i & 1 for x,u in edges.items()) for w in (1,4))
         for i in range(n)]
    score = [sorted((u,sorted(d[j] for j in range(n) if x >> j & 1))
                    for x,u in edges.items() if x >> i & 1) for i in range(n)]
    keys = list(zip(d, score))
    parts = []
    for j in sorted(range(n), key=keys.__getitem__, reverse=True):
        if not parts or keys[j] != keys[parts[-1][0]]:
            parts.append([])
        parts[-1].append(j)
    rest = []
    limit = 1
    for C in parts:
        if limit*factorial(len(C)) <= 1000:
            limit *= factorial(len(C))
            rest.append(permutations(C))
        else:
            rest.append([tuple(C)])

    def labels(g):
        b = [1 << j for C in g for j in C]
        return tuple(edges.get(b[i]+b[j]+b[k]+b[l], 0) for i,j,k,l in indices(n))
    return max(labels(g) for g in product(*rest))


def run():
    cases = {(1,), (4,)}
    for n in range(5,10):
        children = set()
        count = 0
        for h in cases:
            for z in extend(n,h):
                children.add(label(n,z))
                count += 1
        print(n, len(cases), count, len(children))
        cases = children
    if cases:
        raise RuntimeError("a nine-point labeling survived")


if __name__ == "__main__":
    run()
