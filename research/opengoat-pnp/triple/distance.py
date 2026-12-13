"""Signed quintet inventories for nonzero pair sums up to eight columns."""

from collections import Counter
from itertools import combinations


def check(condition):
    if not condition:
        raise ValueError("unexpected incidence pattern")


def tables(d, p, c):
    # Columns 0,...,p-1 are positive and the others negative.
    signs = (1,)*p+(-1,)*(d-p)
    sums = [sum(s for i, s in enumerate(signs) if mask >> i & 1) % 3
            for mask in range(1 << d)]
    masks = [x for x in range(1, 1 << d) if sums[x] == 0]
    same = {x: {y for y in masks if sums[x & y] in (0, c)} for x in masks}
    cross = {x: {y for y in masks if sums[x & y] in (0, 3-c)} for x in masks}

    def reds(prefix, options):
        if len(prefix) == 5:
            counts = [sum((x >> j) & 1 for x in prefix) for j in range(d)]
            if all((-1)**n == s for n, s in zip(counts, signs, strict=True)):
                yield prefix, tuple(5-n for n in counts)
            return
        # Columns with the same sign and red prefix are interchangeable.
        groups = [(1 << p)-1, ((1 << d)-1) ^ ((1 << p)-1)]
        for y in prefix:
            groups = [h for g in groups for h in (g & y, g & ~y) if h]
        for j, x in enumerate(options):
            if any((g & x) > ((g & ~x) & -(g & ~x)) > 0 for g in groups):
                continue
            yield from reds(prefix+(x,), [y for y in options[j:] if y in same[x]])

    def blues(remaining, options, chosen):
        if not any(remaining):
            yield chosen
            return
        # Add the smallest remaining mask covering the first column
        # of largest deficit. Smaller masks missing it may still be used.
        j = remaining.index(max(remaining))
        legal = [x for x in options
                 if all(n or not (x >> i & 1) for i, n in enumerate(remaining))]
        for x in [v for v in legal if v >> j & 1]:
            new = tuple(n-((x >> i) & 1) for i, n in enumerate(remaining))
            yield from blues(new, [v for v in legal if v in same[x]], chosen+(x,))
            legal.remove(x)

    for red, remaining in reds((), masks):
        allowed = sorted(set(masks).intersection(*(cross[x] for x in red)))
        for blue in blues(remaining, allowed, ()):
            columns = {tuple((x >> j) & 1 for x in red+blue) for j in range(d)}
            if len(columns) == d:
                yield red, blue, sums


def triple_test(red, blue, sums, m, c):
    vertices = list(zip(red+blue, (-1,)*5+(1,)*len(blue), strict=True))
    for (x, i), (y, j), (z, k) in combinations(vertices, 3):
        v = (m or 1)*sums[x & y & z]
        if m:
            v += c*(sums[x & y]+sums[x & z]+sums[y & z])
        if v % 3 not in (0, (i*j*k) % 3):
            return False
    return True


def verify():
    for c in (1, 2):
        counts, after = Counter(), Counter()
        for d in range(4, 9):
            for p in range(d+1):
                if (2*p-d) % 3:
                    continue
                for red, blue, sums in tables(d, p, c):
                    if not any(sums[x & y] for x, y in combinations(red+blue, 2)):
                        check(d == 8)
                        continue
                    used = len(blue)
                    counts[used] += 1
                    for m in (0, 1, -1):
                        # b = 5 + 3*c + (m mod 3) + 9*k, k >= 0.
                        if not m and (used < 5+3*c or (used-5-3*c) % 9):
                            continue
                        if not triple_test(red, blue, sums, m, c):
                            continue
                        after[m, used] += 1
                        check(m != 0)
                        check(used+(1 if m == 1 else 5) < 5+3*c+m % 3)
        print('c', c, 'used blues and counts', sorted(counts.items()))
        print('after triple tests ((m, used), count)', sorted(after.items()))


if __name__ == '__main__':
    verify()
