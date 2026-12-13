"""Parity patterns on the triples with two red vertices."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'higher'))
from flowproof import pred, require, system

BLUE = tuple(range(9))
PAIRS = tuple(combinations(BLUE, 2))


def graphs(n, used, start=0, edges=()):
    # Previously unseen vertices receive the next free labels in order.
    if n == 0:
        yield edges, used
        return
    for j in range(start, len(PAIRS)):
        a, b = PAIRS[j]
        if a <= used and b <= used+int(a == used):
            yield from graphs(n-1, max(used, b+1), j+1, edges+((a, b),))


def triples(n, degree, mixed):
    active = [i for i in BLUE if degree[i]]
    options = list(combinations(active, 3))
    residues = {edge: -mixed[edge] for edge in PAIRS}

    def extend(chosen, start):
        left = n-len(chosen)
        if not left:
            if all(x % 3 != 2 for x in residues.values()):
                yield chosen, tuple(e for e in PAIRS if residues[e] % 3)
            return
        first = min(i for i in BLUE if degree[i])
        for j in range(start, len(options)):
            t = options[j]
            if t[0] > first:
                break
            if any(degree[i] <= 0 for i in t):
                continue
            for i in t:
                degree[i] -= 1
            for e in combinations(t, 2):
                residues[e] += 1
            if max(degree) < left and all(
                    x % 3 != 2 or (degree[a] and degree[b])
                    for (a, b), x in residues.items()):
                yield from extend(chosen+(t,), j+1)
            for i in t:
                degree[i] += 1
            for e in combinations(t, 2):
                residues[e] -= 1

    yield from extend((), 0)


def patterns(t):
    for e in (0, 1):
        for w in range(1+e, t+1, 3):
            for u in range(e, t-w+1, 3):
                for v in range(e, (t-w-u)//2+1, 3):
                    r = t-w-u-v
                    if r % 3 == e and 2*v >= u:
                        yield from assign(e, w, u, v, r)


def assign(e, w, u, v, r):
    for a, h in graphs(v, u):
        for b, used in graphs(r, h):
            mixed = Counter(a+b)
            m = [tuple((sum(i in edge for edge in graph)-int(i < u)) % 3
                       for i in BLUE) for graph in (a, b)]
            if any(2 in row or sum(row) % 3 != e for row in m):
                continue
            degree = [range((m[0][i]+m[1][i]+int(i < u)) % 3, w+1, 3)
                      for i in BLUE]
            for values in product(*degree):
                if sum(values) != 3*w or any(values[i] < values[i+1]
                                             for i in range(used, 8)):
                    continue
                for W, H in triples(w, list(values), mixed):
                    require(all((sum(i in p for p in H)-m[0][i]-m[1][i]) % 3 == 0
                                for i in BLUE))
                    yield e, u, a, b, W, H, tuple(m)


def inventory(pattern):
    e, u, a, b, W, H, m = pattern

    def parity(t):
        vertices = tuple(i for i in t if i < 9)
        reds = len(t)-len(vertices)
        if len(t) == 1:
            return reds
        if len(t) == 2:
            if reds == 0:
                return int(vertices in H)
            if reds == 1:
                return 1-m[t[-1]-9][vertices[0]]
            return e
        if reds == 0:
            return int(vertices in W)
        if reds == 1:
            return int(vertices not in (a, b)[t[-1]-9])
        return int(vertices[0] < u)

    def item(t):
        k = len(t)
        color = sum(i >= 9 for i in t)
        odd = parity(t) if k < 4 else -1
        residue = sum(parity(t[:j]+t[j+1:]) for j in range(k)) % 3
        return (k, color, odd, residue)

    counts = Counter(item(t) for k in (2, 3, 4) for t in combinations(range(11), k))
    return tuple(sorted(counts.items()))


def population(counts, red_zero=False):
    A, b, m, labels = system(2, 'custom', ((2, 9), (1, 0), 8), True)
    def key(s, x, y):
        k = sum(s)
        return (k, s[0], x % 2 if k < 4 else -1, pred(k, x, y))

    q = dict(counts)
    cols = [j for j, label in enumerate(labels)
            if (sum(label[0]) not in (2, 3, 4) or key(*label) in q)
            and (not red_zero or label[0] != (2, 0) or label[2] == 0)]
    rows = [[int(key(*labels[j]) == item) for j in cols] for item in q]
    rows.extend([row[j] for j in cols] for row in A)
    return rows, list(q.values())+b, m+len(q)


def verify():
    cases = [list(patterns(t)) for t in range(10)]
    require([len(row) for row in cases] == [0, 0, 0, 0, 0, 0, 0, 135, 1, 0])
    inventories = sorted(set(map(inventory, cases[7])))
    require(len(inventories) == 2)
    inventories.append(inventory(cases[8][0]))
    records = json.loads(Path(__file__).with_suffix('.json').read_text())
    for i, (counts, w) in enumerate(zip(inventories, records, strict=True)):
        rows, b, m = population(counts, red_zero=(i == 2))
        require(len(w) == len(rows) and all(type(x) is int for x in w))
        require(all(x >= 0 for x in w[m:]))
        def dot(v):
            return sum(x*y for x, y in zip(w, v, strict=True))
        lower = min(dot(v) for v in zip(*rows, strict=True))
        gap = dot(b)-1024*lower
        require(gap < 0)
        label = 'Seven discrepancies' if i < 2 else 'Eight with blue exponent zero'
        print(label+', certificate value', gap)
    require(cases[8][0] == (
        1, 1, ((0, 1),), ((0, 1), (1, 2), (1, 3), (4, 5)),
        ((0, 4, 5), (1, 2, 3)), ((0, 1), (0, 4), (0, 5), (2, 3)),
        ((0, 1, 0, 0, 0, 0, 0, 0, 0), (0, 0, 1, 1, 1, 1, 0, 0, 0))))
    print('Eight discrepancies, one pattern up to relabeling')


if __name__ == '__main__':
    verify()
