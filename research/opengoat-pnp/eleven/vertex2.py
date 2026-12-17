"""A maximum eight-set excludes inventory 25 in the two-red case."""

from collections import defaultdict
from pathlib import Path
import json

import blueeven as be
import few
import rim2
from flowproof import pred, require, system


def groups(z):
    labels = be.population((2, 3))[-1]
    low = be.known(labels, be.reduced(labels)[1], z)
    return few.triple_states({labels[k]: n for k, n in low.items()})


def blue_vertex(z, lists):
    # Use the sum and parity conditions of few.md at c.
    a, b, c = lists
    excess = (3*sum(n for x, y, n in a if x % 2)
              - sum(n for x, y, n in b if x % 2 == 0))
    pools = []
    for i, size in enumerate((28, 16)):
        pool = defaultdict(list)
        for u in few.bounded(lists[i], size):
            if i == 0 and u[5] != 1:
                continue
            value = sum(few.R(x, y)*k for (x, y, n), k in zip(lists[i], u, strict=True))
            e = sum(k for (x, y, n), k in zip(lists[i], u, strict=True) if x % 2 != i)
            pool[e % 3, value].append((e, u))
        pools.append(pool)
    for degree in range(3):
        target = 523 + 5*(100-9*degree) - 6*111 + 66
        for j, (x, y, n) in enumerate(c):
            if not n:
                continue
            last = tuple(int(i == j) for i in range(len(c)))
            for (r, s), pool in pools[1].items():
                if r != 2*(x % 2):
                    continue
                for w, u in pools[0].get((x % 2, target-s-few.R(x, y)), []):
                    for v, t in pool:
                        if 0 <= 2*w-v <= excess:
                            yield (*z, degree, 0, *u, *t, *last)


def odd(row, counts):
    return sum((x % 2)*k for (x, y, n), k in zip(row, counts, strict=True))


def bounds(row, counts):
    return [(x, y, k) for (x, y, n), k in zip(row, counts, strict=True)]


def pair(rows, lists):
    for t in rows:
        a, b = lists[:2]
        outside = [[n-k for (x, y, n), k in zip(row, u, strict=True)]
                   for row, u in ((a, t[20:27]), (b, t[27:33]))]
        for s in few.bounded(bounds(a, outside[0]), 6):
            for v in few.bounded(bounds(b, outside[1]), 2):
                if (odd(a, s)+odd(b, v)) % 3 == 1:
                    yield (*t, *s, *v)


def extensions(row, star, edge, n):
    for u in few.bounded(bounds(row, star), 2*n):
        a = tuple(v+w for v, w in zip(u, edge, strict=True))
        value = sum(few.R(x, y)*k for (x, y, _), k in zip(row, a, strict=True))
        p = odd(row, a)
        e = odd(row, edge)
        for l in range(n+1):
            for m in range(n+1-l):
                h = n-l-m
                q, rem = divmod(p-l-2*m, 3)
                if rem or not (0 <= q <= h and q <= e <= q+l+m):
                    continue
                counts = (0, 0, 0, l, 0, 0, 0, m, 0, 0, 0, h)
                yield 43*l+44*m+48*h-value, a, counts


def combined(rows, lists):
    for t in rows:
        pool = defaultdict(list)
        blue = list(t[20:27])
        blue[5] -= 1  # T itself
        for score, a, q in extensions(lists[0], blue, t[39:46], 6):
            pool[score].append((a, q))
        for score, b, p in extensions(lists[1], t[27:33], t[46:52], 2):
            for j in range(t[18]+1):
                for w in range(t[18]-j, 3-j):
                    for a, q in pool.get(108+54*j+9*w-score, []):
                        if p[-1]+q[-1]:
                            yield (*t, j, w, *a, *b, *q, *p)


def population(d, r):
    sizes = (2, 1, 6-d+r, d-r, 2-r, r)
    blocks, red, low = zip(*[(p, c, l) for p, c, l in
        zip(sizes, (0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 0, 1), strict=True) if p])
    rows, b, m, states = system(2, 'custom', (blocks, red, 8), True)

    def keep(s, x, y):
        a = be.dot(s, red)
        if sum(s) == 2:
            if (x-a) % 2 or (a == 2 and (x, y) != (2, 3)):
                return False
            return ((x, y) == (2, 7)) == (s[0] == 2)
        if sum(s) == 3:
            if (x, y) == (3, 8) and s[:2] != (2, 1):
                return False
            return pred(3, x, y) == a*(3-a) % 3
        if sum(s) == 4 and s[:2] == (2, 1):
            return x % 2 == 0 and (y != 7) == bool(be.dot(s, low))
        return True

    ix = [j for j, t in enumerate(states) if keep(*t)]
    rows = [[row[j] for j in ix] for row in rows]
    states = [states[j] for j in ix]

    extra = [[int((be.dot(s, red), sum(s), x, y) == (t[0], sum(t), a, c))
              for s, x, y in states] for t, _, options in be.GROUPS for a, c in options]
    return extra, rows, b, m, states


def matrices(lists):
    extra, rows, b, m, states = population(0, 0)

    def indicator(test):
        return [int(test(*t)) for t in states]

    def triples(test, groups):
        return [indicator(lambda s, x, y: sum(s) == 3 and test(s)
                          and (s[-1], x, y) == (r, a, c))
                for r, row in enumerate(groups) for a, c, n in row]

    extra += [indicator(lambda s, x, y: s[1] and sum(s) == 2 and (x, y) == (2, v))
             for v in (1, 7)]
    extra += triples(lambda s: s[1], lists)
    yield extra+rows, b, m
    extra += triples(lambda s: s[:2] == (2, 0), lists[:2])
    yield extra+rows, b, m
    extra += [indicator(lambda s, x, y: sum(s) == 2 and s[0]+s[1] == v
                        and (x, y) == (2, 1)) for v in (2, 1)]
    extra += triples(lambda s: sum(s[:2]) == 2, lists[:2])
    extra += [indicator(lambda s, x, y: sum(s) == 4 and s[:2] == (2, 1)
                        and (s[-1], x, y) == (r, a, c))
              for r in range(2) for a in (0, 2, 4) for c in (1, 3, 5, 7)]
    yield extra+rows, b, m


def incidence(d, r, records):
    extra, rows, b, m, states = population(d, r)
    extra += [[int(sum(s) == 2 and s[:2] == t and (x, y) == (2, 1))
               for s, x, y in states] for t in ((1, 1), (1, 0), (0, 1))]
    n = len(extra)
    inv = rim2.inventories()
    left = [(*inv[i], j, k, l) for i in (15, 16, 27, 37)
            for j in range(3) for k in range(3-j) for l in range(3-j-k)]
    for record in records:
        w = be.expand(record, n+len(rows))
        require(min(w[n+m:]) >= 0)
        gap = be.dot(w[n:], b)-1024*min(be.combine(w, extra+rows))
        left = [t for t in left if gap+be.dot(w[:n], t) >= 0]
    print('incidence', d, r, len(records), len(left))
    for t in left:
        j, k, l = t[-3:]
        require(1 <= 2*j+k+l <= 3 and j+l <= 1)
        if d:
            require(j+k >= 1)


def verify():
    z = rim2.inventories()[25]
    lists = groups(z)
    require(lists[0][5] == (3, 8, 1))
    require(z[:2] == [2, 1])
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    inputs = (blue_vertex, pair, combined)
    primary, secondary = data
    left = z
    for f, (rows, b, m), records in zip(inputs, matrices(lists), primary, strict=True):
        left = list(f(left, lists))
        count = len(left)
        n = len(rows)-len(b)
        for record in records:
            w = be.expand(record, len(rows))
            require(min(w[n+m:]) >= 0)
            gap = be.dot(w[n:], b)-1024*min(be.combine(w, rows))
            left = [t for t in left if gap+be.dot(w[:n], t) >= 0]
        print(f.__name__, count, len(records), len(left))
    require(not left)
    for (d, r), records in zip(((0, 0), (1, 1), (1, 0)), secondary, strict=True):
        incidence(d, r, records)


if __name__ == '__main__':
    verify()
