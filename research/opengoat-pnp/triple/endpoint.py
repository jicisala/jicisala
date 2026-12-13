"""Degree-five quintet errors with eight terms and zero pair sums."""

from itertools import combinations, product
from math import prod


def check(ok):
    if not ok:
        raise ValueError("unexpected result in the eight-term test")


def patterns():
    """Block sizes, red counts in block pairs, common reds, used blues."""
    for sizes in [(1, 1, 1), (1, 1, 2), (1, 1, 3), (1, 2, 2)]:
        choices = [[(r, s) for r, s in combinations(range(k+1), 2)
                    if (r+s) % 2] for k in sizes]
        for colors in product(*choices):
            if sorted(zip(sizes, colors)) != list(zip(sizes, colors)):
                continue
            for common in range(6-sum(sizes)):
                reds = common+sum(map(sum, colors))
                if reds <= 5:
                    yield sizes, colors, common, 5+sum(sizes)-reds


def support(pattern):
    """Use red bits 0 through 4, then blue bits."""
    sizes, colors, common, blues = pattern
    start = [5, 0]

    def block(length, reds):
        mask = 0
        for j, k in enumerate((length-reds, reds)):
            mask |= ((1 << k)-1) << start[j]
            start[j] += k
        return mask

    core = block(5-sum(sizes), common)
    cells = [tuple(block(k, r) for r in pair) for k, pair in zip(sizes, colors)]
    check(start[0] == 5+blues and start[1] <= 5)
    return [core | sum(choice) for choice in product(*cells)]


def base(z, m, quintets, red):
    """Return the constant and multiplier of the sum of pair errors."""
    def margin(mask):
        return sum((-1)**(y & red).bit_count() for y in quintets if y & mask == mask)

    if z.bit_count() == 3:
        return m*margin(z), 1
    check(z.bit_count() == 4)
    total = sum(margin(z ^ (1 << i)) for i in range(z.bit_length()) if z >> i & 1)
    return m*margin(z)+total, -m


def graphs(pattern, m):
    n = 5+max(6, pattern[-1])
    quintets = support(pattern)
    pairs = [(1 << i)+(1 << j) for i in range(n) for j in range(i)]
    conditions = [[] for _ in pairs]
    for k in (3, 4):
        for t in combinations(range(n), k):
            z = sum(1 << i for i in t)
            constant, scale = base(z, m, quintets, 31)
            # Exclude -chi_A on each triple and quartet.
            forbidden = ((-(-1)**(z & 31).bit_count()-constant)*scale) % 3
            ids = sorted(pairs.index((1 << i)+(1 << j)) for i, j in combinations(t, 2))
            conditions[ids[-1]].append((ids[:-1], forbidden))

    def extend(values):
        j = len(values)
        if j == len(pairs):
            yield tuple(x for x, v in zip(pairs, values) if v)
            return
        choices = [0, (-1)**(pairs[j] & 31).bit_count() % 3]
        for earlier, forbidden in conditions[j]:
            v = (forbidden-sum(values[i] for i in earlier)) % 3
            if v in choices:
                choices.remove(v)
                if not choices:
                    return
        for v in choices:
            yield from extend(values+(v,))

    yield from extend(())


def submasks(y):
    x = y
    while True:
        yield x
        if not x:
            return
        x = (x-1) & y


def face(n):
    """Relabel the remaining patterns and recover the signs on a face."""
    if n == 9:
        # Three red-blue pairs. The two extra reds occur in every quintet.
        red = 1+4+16+64+128
        quintets = [64+128+sum(t) for t in product((1, 2), (4, 8), (16, 32))]

        def label(x):
            return (tuple(sorted((x >> i) & 3 for i in (0, 2, 4))),
                    ((x >> 6) & 3).bit_count(), x >> 8)
    else:
        check(n == 11)
        # Two red-blue pairs, then a red triple versus a blue triple.
        red = 1+4+112
        quintets = [sum(t) for t in product((1, 2), (4, 8), (112, 896))]

        def label(x):
            return (tuple(sorted((x >> i) & 3 for i in (0, 2))),
                    ((x >> 4) & 7).bit_count(), ((x >> 7) & 7).bit_count(), x >> 10)

    coefficients = {}
    signs = []
    for x in range(1 << n):
        ref = (-1)**(x & red).bit_count()
        k = x.bit_count()
        known = sum(coefficients.get(y, 0) for y in submasks(x))
        if k <= 5:
            e = base(x, 1, quintets, red)[0] if k in (3, 4) else ref*int(x in quintets)
            coefficients[x] = (e-known) % 3
        else:
            e = known
        check(e % 3 in (0, ref % 3))
        signs.append(-ref if e % 3 else ref)
    return [label(x) for x in range(1 << n)], signs, red


def system(n):
    labels, signs, red = face(n)
    types = sorted(set(labels))
    cols = {s: i for i, s in enumerate(types)}
    index = [cols[s] for s in labels]
    N = len(types)
    d = [sum(signs[x ^ (1 << i)] != signs[x] for i in range(n) if x >> i & 1)
         for x in range(1 << n)]
    factor = [pow(2, 5-2*t, 7) for t in d]
    for x, j in enumerate(index):
        y = index.index(j)
        check(signs[x] == signs[y] and d[x] == d[y])

    rows, domains = [], []
    for i, s in enumerate(types):
        y = labels.index(s)
        k = y.bit_count()
        if k > 5:
            row = [0]*(N+1)
            for x in submasks(y):
                row[index[x]] += (-1)**x.bit_count()
            rows.append(row)
        if n == 9:
            if k >= 5:
                row = [0]*(N+1)
                for x in submasks(y):
                    row[index[x]] += (-1)**x.bit_count()*(1+factor[x])
                rows.append(row)
            if y == red | (1 << 8):
                check(labels.count(s) == 1)
                row = [0]*(N+1)
                row[i] = row[-1] = 1
                rows.append(row)
            domains.append(set(range(7)))
            continue

        j = index[((1 << n)-1) ^ y]
        if i < j:
            row = [0]*(N+1)
            row[i], row[j] = -factor[y], 1
            rows.append(row)
        if k <= 1 or (k == 2 and signs[y] == -1):
            row = [0]*(N+1)
            row[i], row[-1] = 1, 1 if signs[y] == 1 else 2
            rows.append(row)

        # Necessary domain of the orbit mean, allowing independent choices.
        allowed = {pow(2, h, 7) for h in range(k+1) if (-1)**h == signs[y]
                   and (h+5-2*d[y]) % 6 <= n-k}
        length = labels.count(s)
        totals = {0}
        for _ in range(length):
            totals = {(u+v) % 7 for u in totals for v in allowed}
        domains.append({z*pow(length, -1, 7) % 7 for z in totals})
    return rows, domains


def solve(n):
    rows, domains = system(n)
    N = len(domains)
    free, pivots = [], []
    for j in sorted(range(N), key=lambda j: -len(domains[j])):
        k = len(pivots)
        lead = next((i for i in range(k, len(rows)) if rows[i][j] % 7), None)
        if lead is None:
            free.append(j)
            continue
        rows[k], rows[lead] = rows[lead], rows[k]
        inv = pow(rows[k][j], -1, 7)
        line = rows[k] = [a*inv % 7 for a in rows[k]]
        for i, r in enumerate(rows):
            if i != k and r[j] % 7:
                rows[i] = [(a-r[j]*b) % 7 for a, b in zip(r, line)]
        pivots.append(j)

    tail = rows[len(pivots):]
    check(all(not any(a % 7 for a in r[:-1]) for r in tail))
    inconsistent = any(r[-1] % 7 for r in tail)
    print('bits, columns, equations, rank, augmented rank', n, N, len(rows),
          len(pivots), len(pivots)+int(inconsistent))
    if n == 9:
        check(inconsistent)
        return

    check(not inconsistent)
    # Test a pivot as soon as its final free coordinate is assigned.
    tests = [[] for _ in range(len(free)+1)]
    for r, j in zip(rows, pivots):
        if len(domains[j]) == 7:
            continue
        terms = [(i, r[v]) for i, v in enumerate(free) if r[v]]
        tests[terms[-1][0]+1 if terms else 0].append((terms, r[-1], domains[j]))

    def viable(z):
        for terms, rhs, allowed in tests[len(z)]:
            if (rhs-sum(a*z[i] for i, a in terms)) % 7 not in allowed:
                return False
        if len(z) == len(free):
            return True
        return any(viable(z+(v,)) for v in domains[free[len(z)]])

    sizes = [len(domains[j]) for j in free]
    print('free domain sizes and product', sizes, prod(sizes))
    check(not viable(()))


def verify():
    cases = list(patterns())
    found = [(p, m, g) for p in cases for m in (1, -1) for g in graphs(p, m)]
    print('cube patterns', len(cases), 'survivors', found)
    check(found == [
        (((1, 1, 1), ((0, 1), (0, 1), (0, 1)), 2, 3), 1, ()),
        (((1, 1, 3), ((0, 1), (0, 1), (0, 3)), 0, 5), 1, ()),
    ])
    solve(9)
    solve(11)


if __name__ == '__main__':
    verify()
