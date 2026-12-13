"""Check the height and pair results on ten bits with integer degree caps (4, 6).

Run python -B quartic10.py with quartic10.json in the same directory.
All verification uses Python integers. See quartic10.md.
"""
from itertools import combinations_with_replacement, product
import json
from math import comb, prod
from pathlib import Path


def parts(P):
    return product(*(range(v + 1) for v in P))


def choose(S, L):
    return prod(comb(s, t) for s, t in zip(S, L))


def measurements(k, x, y):
    f, fc = 2**x, 2**y
    g, gc = 2**(k - x), 2**(10 - k - y)
    r = f - fc
    return f, g, f*f, f*fc, r*r, r*f, r*(g - gc)


def system(P, red, forced, height, stage):
    """All complementary-pair states and necessary population equalities."""
    states = []
    cost = []
    totals = {}
    for S in parts(P):
        T = tuple(p - s for p, s in zip(P, S))
        k = sum(S)
        if (k, S) > (10-k, T):
            continue
        i = sum(s * color for s, color in zip(S, red))
        totals[S] = choose(P, S) // (2 if S == T else 1)
        for x in range(k + 1):
            if k <= 1 and x != i:
                continue
            for y in range(min(10-k, height) + 1):
                if (x + y) % 2 or (S == T and x > y):
                    continue
                r = k-i if k == 2 and x % 2 else i
                if k <= 2 and (y-x-4+2*r) % 6:
                    continue
                if stage >= 3 and k == 2 and y >= 7:
                    continue
                if stage >= 4 and k == 3 and y == 7 and (i > 0 or x == 1):
                    continue
                if stage == 5:
                    if k == 2 and x != i:
                        continue
                    if k == 3:
                        edges = i * (3-i)
                        flips = edges if x % 2 == 0 else 3 - edges
                        if (y-x-4+2*flips) % 6:
                            continue
                if S in forced and (x, y) != forced[S]:
                    continue
                cost.append(int(x != i or y != 4-i))
                states.append((S, T, measurements(k, x, y),
                               measurements(10-k, y, x), (-1)**k))

    rows, rhs = [], []

    def add(row, value=0):
        if any(row) or value:
            rows.append(row)
            rhs.append(value)

    for U, value in totals.items():
        add([int(U == s[0]) for s in states], value)
    for L in parts(P):
        if sum(L) >= 6:
            continue
        factors = [(sign * choose(S, L), sign * choose(T, L))
                   for S, T, *_rest, sign in states]
        for j, cap in enumerate((4, 6, 8, 8, 6, 7, 8)):
            if sum(L) + cap < 10:
                add([u * a[j] + v * b[j]
                     for (u, v), (_, _, a, b, _) in zip(factors, states)])
    return rows, rhs, cost


def cases():
    for p in (1, 4, 7, 10):
        yield (p, 1), ((1, p-1, 10-p), (1, 1, 0), {(1, 0, 0): (1, 9)}, 9, 1)
        for i, x, y in [(0, 1, 7), (1, 0, 8), (2, 2, 8)]:
            if i <= p and 2-i <= 10-p:
                P = (i, 2-i, p-i, 8-p+i)
                yield (p, 2, i), (P, (1, 0, 1, 0), {(i, 2-i, 0, 0): (x, y)}, 8, 2)
        for i in range(4):
            if i > p or 3-i > 10-p:
                continue
            P = (i, 3-i, p-i, 7-p+i)
            for x in (1, 3):
                if i == 0 and x == 3 and p in (1, 4):
                    continue
                yield (p, 3, i, x), (P, (1, 0, 1, 0), {(i, 3-i, 0, 0): (x, 7)}, 8, 3)
        if p in (1, 4):
            P = (1, 1, 1, p, 7-p)
            pairs = [(0, 1, 1, 0, 0), (1, 0, 1, 0, 0), (1, 1, 0, 0, 0)]
            patterns = list(combinations_with_replacement([(0, 4), (2, 0), (2, 6)], 3))
            patterns.append(((1, 1),) * 3)
            for j, values in enumerate(patterns):
                forced = dict(zip(pairs, values))
                forced[(1, 1, 1, 0, 0)] = (3, 7)
                yield (p, 4, j), (P, (0, 0, 0, 1, 0), forced, 8, 4)


        yield (p, 5), ((p, 10-p), (1, 0), {}, 6, 5)


def verify(data):
    counts = [0] * 5
    for key, args in cases():
        rows, rhs, cost = system(*args)
        w = data[str(key)]
        if len(w) != len(rows) or not all(type(t) is int for t in w):
            raise ValueError(key)

        def dot(v):
            return sum(t * z for t, z in zip(w, v))

        if key == (4, 5):
            scale = 10**8
            loss = min(dot(column) - scale * err
                       for column, err in zip(zip(*rows), cost))
            upper = dot(rhs) - 512 * loss
            print("Discrepancy bound", upper, "/", scale)
            if not 0 <= upper < scale:
                raise ValueError(key)
        elif dot(rhs) >= 512 * min(map(dot, zip(*rows))):
            raise ValueError(key)
        counts[key[1]-1] += 1
    print("Verified cases by stage", counts)
    print("Agreement through pairs implies a split.")
    print("Ten coordinates, degree caps (4,6), maximum h at most 6.")


if __name__ == "__main__":
    verify(json.loads(Path(__file__).with_suffix(".json").read_text()))
