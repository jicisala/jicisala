"""Integer checks for two red vertices and even blue pairs."""

from itertools import product
from math import comb
from pathlib import Path
import json

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from flowproof import SCALE, pred, require, system, values

CASES = (
    ((0, 1), 42, 8, 94),
    ((0, 7), 61, 8, 167),
    ((2, 3), 45, 9, 90),
)

# Coordinates retained after removing one entry per stratum.
GROUPS = (
    ((0, 2), (0, 5), ((2, 1), (2, 7))),
    ((0, 3), (0, 5), ((1, 0), (1, 6), (2, 1), (2, 7), (3, 2), (3, 8))),
    ((1, 2), (1, 4), ((0, 1), (0, 7), (2, 3), (3, 0), (3, 6))),
    ((2, 1), (2, 3), ((0, 1), (0, 7), (1, 4), (3, 0), (3, 6))),
)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def combine(weights, rows):
    return [dot(weights, col) for col in zip(*rows, strict=True)]


def expand(pairs, length):
    out = [0] * length
    for i, v in pairs:
        require(type(i) is int and 0 <= i < length)
        require(type(v) is int and v != 0 and out[i] == 0)
        out[i] = v
    return out


def population(rr):
    rows, rhs, m, states = system(2, 'nine', 0, True)

    def keep(s, x, y):
        i, j = s
        if y > 8 or (s == (2, 0) and (x, y) != rr):
            return False
        if i+j == 2 and (x-i) % 2:
            return False
        return i+j != 3 or pred(3, x, y) == i*j % 3

    columns = [k for k, s in enumerate(states) if keep(*s)]
    labels = [states[i] for i in columns]
    return [[r[i] for i in columns] for r in rows], rhs, m, labels


def reduced(labels):
    small = [j for j, (s, x, y) in enumerate(labels) if sum(s) <= 3]
    keep = []
    for s, other, options in GROUPS:
        keep.extend(labels.index((s, x, y)) for x, y in options)
    omitted = [j for j in small if j not in keep]
    require(len(omitted) == 9)
    require(len({labels[j][0] for j in omitted}) == len(omitted))
    return small, keep


def bounds(rows, rhs, m, labels, cost, upper, pairs):
    w = expand(pairs, len(rows))
    require(all(x >= 0 for x in w[m:]))
    delta = min(v - SCALE*g for v, g in zip(combine(w, rows), cost, strict=True))
    require(dot(w, rhs)-1024*delta < SCALE*(upper+1))


def equations(rows, rhs, m, keep, data):
    result = []
    for divisor, pairs in data:
        require(type(divisor) is int and divisor > 0)
        w = expand(pairs, m)
        v = combine(w, rows[:m])
        require(all(x == 0 for i, x in enumerate(v) if i not in keep))
        raw = [v[i] for i in keep] + [-dot(w, rhs[:m])]
        require(all(x % divisor == 0 for x in raw))
        result.append([x//divisor for x in raw])
    require([row[2:8] for row in result] == [
        [378, 756, 0, 2268, 0, 5292],
        [0, -1890, 378, -5670, 0, -13230],
        [0, 756, 0, 2268, 378, 5292],
        [0, 0, 0, 0, 0, 0],
    ])
    return result


def profiles(rr, target, caps, matrix):
    def evaluate(j, vector):
        return tuple(dot(row[j:j+len(vector)], vector) for row in matrix)

    def key(t):
        return (t[0] % 378, t[1] % 378, t[2] % 378, t[3])

    # The first three entries of the one-red group count even exponents.
    buckets = {}
    for w in product(*(range(n+1) for n in caps[8:13])):
        if sum(w[:3]) % 3 or sum(w) > 72:
            continue
        buckets.setdefault(key(evaluate(8, w)), []).append(w)
    for p, q in product(range(caps[0]+1), range(caps[1]+1)):
        if p+q == 0 or p+q > 36:
            continue
        for u in product(*(range(n+1) for n in caps[13:18])):
            if sum(u) > 9 or sum(u[2:]) % 3:
                continue
            need = tuple(-row[-1]-row[0]*p-row[1]*q-dot(row[13:18], u)
                         for row in matrix)
            for w in buckets.get(key(need), []):
                v = evaluate(8, w)
                r, s, t = ((a-b)//378 for a, b in zip(need[:3], v[:3]))
                limit = min(84, target-1-p-q-sum(w)-sum(u)-int(rr[0] != 2))
                for b in range(caps[3]+1):
                    for d in range(caps[5]+1):
                        for f in range(caps[7]+1):
                            j = b+3*d+7*f
                            a, c, e = r-2*j, s+5*j, t-2*j
                            if not (0 <= a <= caps[2] and 0 <= c <= caps[4]
                                    and 0 <= e <= caps[6]):
                                continue
                            if a+b+c+d+e+f > limit or (a+b+e+f) % 3 != 1:
                                continue
                            yield (p, q, a, b, c, d, e, f, *w, *u)


def known(labels, keep, z):
    out = {i: v for i, v in zip(keep, z, strict=True)}
    for j, (s, x, y) in enumerate(labels):
        if sum(s) <= 3 and j not in out:
            a, b = s
            out[j] = comb(2, a)*comb(9, b)-sum(
                v for i, v in out.items() if labels[i][0] == s)
    require(min(out.values()) >= 0 and sum(out.values()) == 232)
    return out


def red_rows(labels):
    # Mark the first of the two red vertices.
    marked = [((a, i-a, j), x, y) for (i, j), x, y in labels
              for a in range(2) if 0 <= i-a <= 1]
    rows, rhs = [], []
    for S in sorted(set(s for s, x, y in marked)):
        rows.append([int(s == S) for s, x, y in marked])
        rhs.append(comb(9, S[2]))
    for a, b, c in product(range(2), range(2), range(6)):
        for i, d in enumerate((5, 6, 10, 8, 9, 9, 10, 10)):
            if a+b+c+d >= 11:
                continue
            row = []
            for (p, q, t), x, y in marked:
                k = p+q+t
                u = (p >= a)*(q >= b)*comb(t, c)
                v = (1-p >= a)*(1-q >= b)*comb(9-t, c)
                row.append((-1)**k*(u*values(k, x, y)[i]
                                  - v*values(11-k, y, x)[i]))
            rows.append(row)
            rhs.append(0)
    return rows, rhs, len(rows), marked


def splits(labels, marked, low):
    counts = {labels[j]: v for j, v in low.items()}
    states = [z for z in counts if z[0] == (1, 2)]

    u = sum(v for (s, x, y), v in counts.items() if s == (2, 1) and x % 2)
    total = sum(counts[z] for z in states if z[1] % 2 == 0)

    def possible(n):
        return n % 3 == 0 and 2*n >= u and (u != 0 or n != 3)

    for parts in product(*(range(counts[z]+1) for z in states)):
        if sum(parts) != 36:
            continue
        first = dict(zip(states, parts))
        n = sum(v for (_, x, y), v in first.items() if x % 2 == 0)
        if not possible(n) or not possible(total-n):
            continue
        if sum((2*v-counts[z]) * (2**z[1]+2**z[2])
               for z, v in first.items()) != 0:
            continue
        out = {}
        for k, ((p, q, t), x, y) in enumerate(marked):
            if p+q+t > 3:
                continue
            z = ((p+q, t), x, y)
            n = counts[z]
            if p+q == 1:
                h = first[z] if t == 2 else n//2
                n = h if p else n-h
            out[k] = n
        require(min(out.values()) >= 0 and sum(out.values()) == 232)
        yield out


def cut_table(model, data):
    rows, rhs, m, labels = model
    table = []
    for record in data:
        w = expand(record, len(rows))
        require(all(x >= 0 for x in w[m:]))
        v = combine(w, rows)
        loss = min(x for x, (s, _, _) in zip(v, labels) if sum(s) > 3)
        table.append((v, dot(w, rhs)-792*loss))
    return table


def passes(low, table):
    return all(sum(v[j]*x for j, x in low.items()) <= b for v, b in table)


def verify(case, data):
    rr, target, maximum, four = case
    model = population(rr)
    rows, rhs, m, labels = model
    small, keep = reduced(labels)
    bb = [int(s == (0, 2) and x == 2) for s, x, y in labels]
    check = lambda g, n, w: bounds(rows, rhs, m, labels, g, n, w)
    check(bb, maximum, data['max'])
    check([-x for x in bb], -1, data['min'])
    check([-int(i+j <= 4 and i != x) for (i, j), x, y in labels],
          -four, data['four'])
    cost = [int(i+j <= 3 and i != x) for (i, j), x, y in labels]
    matrix = equations(rows, rhs, m, keep, data['eq'])
    caps = []
    for j, (upper, w) in zip(keep, data['cap'], strict=True):
        require(type(upper) is int and upper >= 0)
        bounds(rows+[cost], rhs+[target-1], m, labels,
               [int(i == j) for i in range(len(labels))], upper, w)
        caps.append(upper)
    general = cut_table(model, data['general'])
    marked = red_rows(labels)
    separate = cut_table(marked, data['separate'])
    count = alive = tested = 0
    for z in profiles(rr, target, caps, matrix):
        count += 1
        low = known(labels, keep, z)
        if passes(low, general):
            alive += 1
            for sub in splits(labels, marked[-1], low):
                tested += 1
                require(not passes(sub, separate))
    print(rr, 'profiles', count, 'after cuts', alive, 'splits', tested)


if __name__ == '__main__':
    content = json.loads(Path(__file__).with_suffix('.json').read_text())
    for case, data in zip(CASES, content, strict=True):
        verify(case, data)
