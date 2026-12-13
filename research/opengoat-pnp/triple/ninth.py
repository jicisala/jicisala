"""Nine exceptional quintets, nonzero pair sums, standard library."""

from itertools import combinations


def verify(p, c, m):
    signs = (1,)*p+(-1,)*(9-p)
    low = 5+3*c+(m % 3)-(0, 1, 5)[m % 3]
    sums = [sum(s for i, s in enumerate(signs) if x >> i & 1) % 3
            for x in range(512)]
    masks = [x for x in range(1, 512) if sums[x] == 0]
    same = {x: {y for y in masks if sums[x & y] in (0, c)} for x in masks}
    cross = {x: {y for y in masks if sums[x & y] in (0, 3-c)} for x in masks}

    def compatible(x, color, previous):
        for (y, a), (z, b) in combinations(previous, 2):
            v = (m or 1)*sums[x & y & z]
            if m:
                v += c*(sums[x & y]+sums[x & z]+sums[y & z])
            if v % 3 not in (0, (a*b*color) % 3):
                return False
        return True

    def reds(prefix, options, groups):
        # Each group of interchangeable columns has an initial segment
        # selected by the next red row.
        if len(prefix) == 5:
            counts = [sum((x >> j) & 1 for x in prefix) for j in range(9)]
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
            if len({tuple(x >> j & 1 for x in all_rows) for j in range(9)}) == 9:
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
    for red, remaining in reds((), masks, [positive, 511 ^ positive]):
        total += 1
        allowed = sorted(set(masks).intersection(*(cross[x] for x in red)))
        blues(remaining, allowed, ())
    return total


if __name__ == '__main__':
    for c in (1, 2):
        for m in (0, 1, -1):
            counts = [verify(p, c, m) for p in (0, 3, 6, 9)]
            print('c, m, red prefixes', c, m, counts)
