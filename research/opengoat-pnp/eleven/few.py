"""At least three pairs with a wrong exponent when there are two reds."""

from collections import defaultdict
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import json

import blueeven as be
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from flowproof import pred, require, system


def marked_model(d, rr):
    # Mark one blue vertex or the two endpoints of the exceptional pair.
    blocks = ((d, 2, 9-d), (0, 1, 0), 8)
    rows, rhs, m, labels = system(2, 'custom', blocks, True)

    def keep(s, x, y):
        t, a, j = s
        if sum(s) == 3:
            return pred(3, x, y) == a*(3-a) % 3
        if sum(s) != 2:
            return True
        if a == 2:
            return (x, y) == rr
        if a == 1:
            return (x, y) == (1, 4)
        if d == 1:
            return (x, y) in ((0, 5), (2, 1))
        return (x, y) == ((2, 1) if t == 2 else (0, 5))

    cols = [j for j, state in enumerate(labels) if keep(*state)]
    rows = [[r[j] for j in cols] for r in rows]
    ix = [i for i, r in enumerate(rows) if any(r) or rhs[i]]
    return ([rows[i] for i in ix], [rhs[i] for i in ix],
            sum(i < m for i in ix), [labels[j] for j in cols])


def mod7_test(rows, rhs, m, labels):
    # Project the degree equations modulo seven onto sizes at most three.
    large = [i for i, (s, x, y) in enumerate(labels) if sum(s) > 3]
    eq = [[v % 7 for v in r] + [(-b) % 7]
          for r, b in zip(rows[:m], rhs[:m], strict=True)]
    top = 0
    for j in large:
        pivot = next((i for i in range(top, m) if eq[i][j]), None)
        if pivot is None:
            continue
        eq[pivot], eq[top] = eq[top], eq[pivot]
        inv = pow(eq[top][j], -1, 7)
        eq[top] = [v*inv % 7 for v in eq[top]]
        for i in range(top+1, m):
            a = eq[i][j]
            if a:
                eq[i] = [(v-a*u) % 7 for v, u in zip(eq[i], eq[top])]
        top += 1
    require(all(not r[j] for r in eq[top:] for j in large))
    return [r for r in eq[top:] if any(r)]


def survivors(rr, bound, data):
    model = be.population(rr)
    rows, rhs, m, labels = model
    _, keep = be.reduced(labels)
    target = [int(s == (0, 2) and x == 2) for s, x, y in labels]
    be.bounds(rows, rhs, m, labels, [-a for a in target], -1, data['min'])
    caps = []
    for j, (n, record) in zip(keep, data['cap'], strict=True):
        require(type(n) is int and n >= 0)
        goal = [int(i == j) for i in range(len(labels))]
        be.bounds(rows+[target], rhs+[bound], m, labels, goal, n, record)
        caps.append(n)
    require(caps[1] == 0 and caps[0] <= bound)
    eq = be.equations(rows, rhs, m, keep, data['eq'])
    mod = mod7_test(*model)
    profiles = list(be.profiles(rr, 221, caps, eq))
    counts = [len(profiles)]
    tables = [be.known(labels, keep, z) for z in profiles]
    tables = [low for low in tables if all(
        (r[-1]+sum(r[j]*v for j, v in low.items())) % 7 == 0 for r in mod)]
    counts.append(len(tables))
    tests = be.cut_table(model, data['global'])
    tables = [low for low in tables if be.passes(low, tests)]
    counts.append(len(tables))
    marked = be.red_rows(labels)
    tables = [low for low in tables if any(be.splits(labels, marked[-1], low))]
    counts.append(len(tables))
    print(rr, 'low profiles', *counts)
    return [{labels[i]: v for i, v in low.items()} for low in tables]


def triple_states(low):
    return [[(x, y, n) for (s, x, y), n in low.items() if s == (a, 3-a)]
            for a in range(3)]


def bounded(parts, total):
    if len(parts) == 1:
        if total <= parts[0][2]:
            yield (total,)
        return
    for n in range(min(total, parts[0][2])+1):
        for rest in bounded(parts[1:], total-n):
            yield (n, *rest)


def R(x, y):
    return (2**x+2**y)//3


def stars(low):
    groups = triple_states(low)
    excess = (3*sum(n for x, y, n in groups[0] if x % 2)
              - sum(n for x, y, n in groups[1] if x % 2 == 0))
    first, second = [sum(R(x, y)*n for (s, x, y), n in low.items()
                         if sum(s) == k) for k in (1, 2)]
    pools = []
    for i, total in enumerate((28, 16)):
        pool = defaultdict(list)
        for choice in bounded(groups[i], total):
            terms = list(zip(groups[i], choice, strict=True))
            value = sum(R(x, y)*n for (x, y, _), n in terms)
            count = sum(n for (x, y, _), n in terms if x % 2 != i)
            pool[count % 3, value].append((count, choice))
        pools.append(pool)
    for d in (0, 1):
        incident = 8*11+2*6-9*d
        target = second+5*incident-6*first-15*11+21*11
        for j, (x, y, n) in enumerate(groups[2]):
            if not n:
                continue
            last = tuple(int(k == j) for k in range(len(groups[2])))
            for (r, t), entries in pools[1].items():
                if r != 2*(x % 2):
                    continue
                key = (x % 2, target-R(x, y)-t)
                for u, a in pools[0].get(key, []):
                    for v, b in entries:
                        if 0 <= 2*u-v <= excess:
                            yield (d, *a, *b, *last)


def marked_low(low, labels, incident, common=None, degree=0):
    keys = [(i, x, y) for i, states in enumerate(triple_states(low))
            for x, y, n in states]
    values = dict(zip(keys, incident, strict=True))
    both = dict(zip(keys, common, strict=True)) if common is not None else None
    d = 1 if both is None else 2
    out = {}
    for k, ((t, a, j), x, y) in enumerate(labels):
        size = t+a+j
        if size <= 2:
            n = comb(d, t)*comb(2, a)*comb(9-d, j)
            if d == 1 and a == 0 and size == 2:
                count = degree if t == 1 else 1-degree
                n = count if x == 2 else n-count
            out[k] = n
        if size == 3:
            key = (a, x, y)
            total = low[((a, t+j), x, y)]
            e = values[key]
            q = 0 if both is None else both[key]
            out[k] = (total-e+q, e-2*q, q)[t]
    require(min(out.values()) >= 0 and sum(out.values()) == 232)
    return out


def edge_rows(low, labels, pool):
    groups = triple_states(low)
    blue = list(bounded(groups[0], 7))
    mixed = list(bounded(groups[1], 2))
    total = [n for row in groups for x, y, n in row]
    endpoints = [row[1:] for row in pool if row[0] == 1]
    for left, right in combinations_with_replacement(endpoints, 2):
        incident = [x+y for x, y in zip(left, right)]
        for u, v in product(blue, mixed):
            if (sum(x % 2*n for (x, y, _), n in zip(groups[0], u))
                - sum((1-x % 2)*n for (x, y, _), n in zip(groups[1], v))) % 3:
                continue
            common = (*u, *v, *(0 for _ in groups[2]))
            if any(q > min(x, y) or x+y-q > n for q, x, y, n in
                   zip(common, left, right, total, strict=True)):
                continue
            yield marked_low(low, labels, incident, common)


def verify(rr, data):
    bound = 2-int(rr[0] != 2)
    tables = survivors(rr, bound, data)
    one = marked_model(1, rr)
    two = marked_model(2, rr)
    tests = be.cut_table(one, data['stars'])
    ecuts = be.cut_table(two, data['edges'])
    candidates = accepted = combined = pairs = 0
    for low, weight in zip(tables, data['weights'], strict=True):
        require(low[(0, 2), 2, 1] == 1 and low[(0, 2), 2, 7] == 0)
        pool = []
        for row in stars(low):
            candidates += 1
            small = marked_low(low, one[-1], row[1:], degree=row[0])
            if be.passes(small, tests):
                pool.append(row)
        accepted += len(pool)
        if not pool:
            continue
        if weight is not None:
            require(all(type(w) is int for w in weight))
            target = [2] + [(3-i)*n for i, row in enumerate(triple_states(low))
                            for x, y, n in row]
            require(be.dot(weight, target) < 9*min(be.dot(weight, v) for v in pool))
            continue
        combined += 1
        for labeled in edge_rows(low, two[-1], pool):
            pairs += 1
            require(not be.passes(labeled, ecuts))
    print(rr, 'stars', candidates, accepted, 'profiles left', combined, 'pairs', pairs)


if __name__ == '__main__':
    content = json.loads(Path(__file__).with_suffix('.json').read_text())
    for rr, data in zip(((0, 1), (0, 7), (2, 3)), content, strict=True):
        verify(rr, data)
