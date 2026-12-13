"""Ten exceptional quintets, standard library."""

from itertools import combinations, product, permutations


def verify(p, c, m):
    signs = (1,)*p+(-1,)*(10-p)
    low = 5+3*c+(m % 3)-(0, 1, 5)[m % 3]
    sums = [sum(s for i, s in enumerate(signs) if x >> i & 1) % 3
            for x in range(1024)]
    masks = [x for x in range(1, 1024) if sums[x] == 0]
    same = {x: {y for y in masks if sums[x & y] in (0, c)} for x in masks}
    cross = {x: {y for y in masks if sums[x & y] in (0, 3-c)} for x in masks}

    def compatible(x, color, previous):
        for (y, a), (z, b) in combinations(previous, 2):
            v = (m or 1)*sums[x & y & z]
            if m:
                v += c*(sums[x & y]+sums[x & z]+sums[y & z])
            if v % 3 not in (0, (a*b*color) % 3):
                return False
        for (y, a), (z, b), (w, f) in combinations(previous, 3):
            v = sums[x & y & z & w]
            t = sums[x & y & z]+sums[x & y & w]+sums[x & z & w]+sums[y & z & w]
            if not m:
                if (v+t)%3:
                    return False
                continue
            q = sums[x & y]+sums[x & z]+sums[x & w]+sums[y & z]+sums[y & w]+sums[z & w]
            if (m*v+t-m*c*q+a*b*f*color)%3==0:
                return False
        return True

    def reds(prefix, options, groups):
        # Each group of interchangeable columns has an initial segment
        # selected by the next red row.
        if len(prefix) == 5:
            counts = [sum((x >> j) & 1 for x in prefix) for j in range(10)]
            if all((-1)**n == s for n, s in zip(counts, signs)):
                yield prefix, tuple(5-n for n in counts)
            return
        previous = [(v, -1) for v in prefix]
        for j, x in enumerate(options):
            if any((g & x) > ((g & ~x) & -(g & ~x)) > 0 for g in groups):
                continue
            if compatible(x, -1, previous):
                new = [h for g in groups for h in (g & x, g & ~x) if h]
                yield from reds(prefix+(x,), [y for y in options[j:] if y in same[x]], new)

    def blues(remaining, options, chosen):
        if len(chosen)+sum(remaining)//2 < low:
            return
        if not any(remaining):
            all_rows = red+chosen
            if len({tuple(x >> j & 1 for x in all_rows) for j in range(10)}) == 10:
                if any(sums[x & y] for x, y in combinations(all_rows, 2)):
                    raise ValueError((p, c, m, red, chosen))
            return
        previous = [(x, -1) for x in red]+[(x, 1) for x in chosen]
        j = remaining.index(max(remaining))
        full = sum(1 << i for i, n in enumerate(remaining) if not n)
        legal = [x for x in options if not x & full]
        for x in [v for v in legal if v >> j & 1]:
            if compatible(x, 1, previous):
                new = tuple(n-((x >> i) & 1) for i, n in enumerate(remaining))
                blues(new, [v for v in legal if v in same[x]], chosen+(x,))
            legal.remove(x)

    positive = (1 << p)-1
    total = 0
    for red, remaining in reds((), masks, [positive, 1023 ^ positive]):
        total += 1
        allowed = sorted(set(masks).intersection(*(cross[x] for x in red)))
        blues(remaining, allowed, ())
    return total


def check(ok):
    if not ok:
        raise ValueError("unexpected result in the ten-term test")


def base(z, m, quintets, red):
    """Return the constant and multiplier of the sum of pair errors."""
    def margin(mask):
        return sum((-1)**(y & red).bit_count() for y in quintets if y & mask == mask)

    if z.bit_count() == 3:
        return m*margin(z), 1
    check(z.bit_count() == 4)
    total = sum(margin(z ^ (1 << i)) for i in range(z.bit_length()) if z >> i & 1)
    return m*margin(z)+total, -m


def graphs(quintets, blues, m):
    n = 5+max(6, blues)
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


def families(p):
    """Rows oriented to size four, or five with four majority columns."""
    positive = (1 << p)-1

    def zero(x):
        return ((x & positive).bit_count()-(x & ~positive).bit_count()) % 3 == 0

    masks = [x for x in range(1024) if zero(x) and
             (x.bit_count() == 4 or x.bit_count() == 5 and (x & positive).bit_count() == 4)]

    def visit(rows, options, groups):
        if len({tuple(x >> j & 1 for x in rows) for j in range(10)}) == 10:
            yield rows
        for i, x in enumerate(options):
            if any((g & x) > ((g & ~x) & -(g & ~x)) > 0 for g in groups):
                continue
            new = [h for g in groups for h in (g & x, g & ~x) if h]
            yield from visit(rows+(x,), [y for y in options[i+1:] if zero(x & y)], new)

    yield from visit((), masks, [positive, 1023 ^ positive])


def multiplicities(rows, left=(5,)*10):
    if not rows:
        if len(set(left)) == 1:
            yield [(1023, left[0])]
        return
    x = rows[0]
    for a in range(6):
        for b in range(6):
            if a+b == 0:
                continue
            rest = tuple(t-(a if x >> i & 1 else b) for i, t in enumerate(left))
            if min(rest) >= 0:
                for other in multiplicities(rows[1:], rest):
                    yield [(x, a), (1023 ^ x, b)]+other


def colorings(groups, p):
    for counts in product(*(range(k+1) for _, k in groups)):
        if sum(counts) > 5:
            continue
        red, blue = [], []
        for (x, k), a in zip(groups, counts):
            red.extend([x]*a)
            blue.extend([x]*(k-a))
        parity = 0
        for x in red:
            parity ^= x
        first = (1 << p)-1
        if parity not in (first, 1023 ^ first):
            continue
        labeled = red+[0]*(5-len(red))+blue
        quintets = [sum(1 << i for i, x in enumerate(labeled) if x >> j & 1)
                    for j in range(10)]
        yield quintets, len(blue)


def zero_case():
    types = set()
    for p in (5, 8):
        f = m = z = solutions = 0
        for rows in families(p):
            f += 1
            for groups in multiplicities(rows):
                m += 1
                check(sum(k for _, k in groups) <= 10)
                for quintets, blues in colorings(groups, p):
                    z += 1
                    for mu in (-1, 1):
                        for labels in graphs(quintets, blues, mu):
                            solutions += 1
                            check(mu == 1 and not labels and blues == 5)
                            types.add(matched(quintets))
        print('majority, families, multiplicities, colors, survivors', p, f, m, z, solutions)


    check(types == {1, 2})


def pattern(kind):
    # Use consecutive bit pairs, red before blue.
    red = sum(1 << (2*i) for i in range(5))
    blue = 2*red
    if kind == 1:
        quintets = [color ^ (3 << (2*i)) for i in range(5) for color in (red, blue)]
    else:
        four = [blue-2]+[(red-1) ^ (3 << (2*i)) for i in range(1, 5)]
        quintets = [v+z for z in (1, 2) for v in four]
    return red, quintets


def matched(quintets):
    for kind in (1, 2):
        _, target = pattern(kind)
        for perm in permutations(range(5, 10)):
            mapping = [z for i, j in enumerate(perm) for z in (i, j)]
            # Try each possible distinguished pair in the second pattern.
            for a in range(1 if kind == 1 else 5):
                order = mapping[2*a:]+mapping[:2*a]
                relabeled = {sum(1 << j for i, j in enumerate(order) if x >> i & 1)
                             for x in target}
                if relabeled == set(quintets):
                    return kind
    raise ValueError("unknown quintet pattern")


def submasks(y):
    x = y
    while True:
        yield x
        if not x:
            return
        x = (x-1) & y


def face(n, kind):
    red, quintets = pattern(kind)

    def label(x):
        pairs = tuple(sorted((x >> i) & 3 for i in range(2*(kind-1), 10, 2)))
        return pairs, x >> 10, (x & 3 if kind == 2 else 0)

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
    return [label(x) for x in range(1 << n)], signs


def system(n, kind):
    labels, signs = face(n, kind)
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


def solve(n, kind):
    rows, domains = system(n, kind)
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

    if kind == 2:
        check(inconsistent)
        return
    check(not inconsistent and len(free) == 1)
    j = free[0]
    for z in range(7):
        check(any((r[-1]-r[j]*z) % 7 not in domains[i] for r, i in zip(rows, pivots)))


if __name__ == '__main__':
    for c in (1, 2):
        for m in (0, 1, -1):
            counts = [verify(p, c, m) for p in (2, 5, 8)]
            print('c, m, red prefixes', c, m, counts)
    zero_case()
    solve(11, 1)
    solve(11, 2)
