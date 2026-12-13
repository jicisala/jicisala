"""Check integer certificates for the two caps equal to five on ten bits.

Run python balanced.py beside balanced.json. No numerical solver is needed.
"""
from itertools import combinations
import json
from math import comb
from pathlib import Path


def check(test):
    if not test:
        raise ValueError("Certificate verification failed")


def graphs():
    """Use lower adjacency masks and a fixed nonincreasing degree order."""
    for low in range(11):
        for high in range(11 - low):
            if (low + high) % 2:
                continue
            degree = [8] * high + [5] * (10 - low - high) + [2] * low
            masks = [0] * 10

            def visit(i):
                if i == 10:
                    yield tuple(masks)
                    return
                need = [degree[j] - masks[j].bit_count() for j in range(i, 10)]
                if any(d < 0 or d >= 10 - i for d in need):
                    return
                # Each interval contains vertices with identical fixed data.
                blocks = []
                j = i + 1
                while j < 10:
                    a = j
                    while (j < 10 and degree[j] == degree[a]
                           and masks[j] == masks[a]):
                        j += 1
                    if need[a - i] > 0:
                        blocks.append((a, j))

                def choose(b, remaining):
                    if remaining == 0:
                        yield from visit(i + 1)
                    elif b < len(blocks):
                        a, end = blocks[b]
                        limit = min(end - a, remaining)
                        # Select an initial segment in every block.
                        for k in range(limit + 1):
                            if k:
                                masks[a + k - 1] |= 1 << i
                            yield from choose(b + 1, remaining - k)
                        for k in range(limit):
                            masks[a + k] &= ~(1 << i)

                yield from choose(0, need[0])

            yield from visit(0)


def profiles():
    # Store edge and triple sets as two short bit vectors for each coloring.
    pairs = list(combinations(range(10), 2))
    triples = list(combinations(range(10), 3))
    colorings = {2: [], 5: []}
    for p in colorings:
        for red in combinations(range(10), p):
            if p == 5 and 0 not in red:
                continue  # Exchange F and G.
            colors = set(red)

            def strata(sets):
                return [sum(1 << j for j, s in enumerate(sets)
                            if len(colors.intersection(s)) == c)
                        for c in range(min(p, len(sets[0])) + 1)]

            colorings[p].append((strata(pairs), strata(triples)))
    result = {2: set(), 5: set()}
    count = 0
    for g in graphs():
        count += 1
        edges = sum(1 << j for j, (a, b) in enumerate(pairs) if g[b] >> a & 1)
        one, two = 0, 0
        for j, (a, b, c) in enumerate(triples):
            m = (g[b] >> a & 1) + (g[c] >> a & 1) + (g[c] >> b & 1)
            if m == 1:
                one |= 1 << j
            if m == 2:
                two |= 1 << j
        for p, masks in colorings.items():
            for ep, tp in masks:
                initial = tuple((u & edges).bit_count() for u in ep)
                tail = tuple((u & v).bit_count() for u in tp for v in (one, two))
                result[p].add(initial + tail)
    check(count == 13639)
    check((len(result[2]), len(result[5])) == (3862, 18321))
    return result


def system(p):
    q = 10 - p
    columns = []
    for i in range(p + 1):
        for j in range(q + 1):
            k = i + j
            if (k, i) > (10 - k, p - i):
                continue
            for x in range(k + 1):
                if k <= 1 and x != i:
                    continue
                for y in range(11 - k):
                    if 2 * i == p and 2 * j == q and x > y:
                        continue
                    if (x + y) % 2 == 0:
                        continue
                    if k <= 2 and (y - x - 5 + 2 * (j if k == 2 and x % 2 else i)) % 6:
                        continue
                    columns.append((i, j, x, y))

    rows, rhs = [], []
    for k, i in sorted({(i + j, i) for i, j, x, y in columns}):
        j = k - i
        total = comb(p, i) * comb(q, j)
        if 2 * i == p and 2 * j == q:
            total //= 2
        rows.append([int((i, j) == (a, b)) for a, b, x, y in columns])
        rhs.append(total)

    for factor in range(2):
        for u in range(p + 1):
            for v in range(q + 1):
                if u + v >= 5:
                    continue

                def term(i, j, x):
                    t = i + j - x if factor else x
                    return (-1)**(i + j) * comb(i, u) * comb(j, v) * (1 << t)

                rows.append([term(i, j, x) + term(p-i, q-j, y)
                             for i, j, x, y in columns])
                rhs.append(0)

    for c in range(3):
        rows.append([int(i == c and i + j == 2 and x == 1)
                     for i, j, x, y in columns])
    for c in range(min(p, 3) + 1):
        for z in (1, 2):
            def matches(i, j, x, y):
                if i != c or i + j != 3:
                    return False
                r = (x + 5 - y) // 2
                return ((3 - r if x % 2 else r) - z) % 3 == 0

            rows.append([int(matches(*col)) for col in columns])

    return columns, list(zip(*rows)), tuple(rhs)


def dot(a, b):
    check(len(a) == len(b))
    return sum(x * y for x, y in zip(a, b))


def main():
    data = json.loads(Path(__file__).with_name("balanced.json").read_text())
    all_profiles = profiles()
    for k, p in enumerate((2, 5)):
        remaining = all_profiles[p]
        states, columns, rhs = system(p)
        print("red", p, "profiles", len(remaining), "columns", len(states))
        for weights in data[k]:
            check(all(type(t) is int for t in weights))
            bound = 512 * min(dot(weights, col) for col in columns)
            remaining = {s for s in remaining if dot(weights, rhs + s) >= bound}
        print("remaining", len(remaining))
        if p == 2:
            check(not remaining)
            continue
        check(len(remaining) == 391)
        split = (0, 25, 0, 0, 0, 0, 50, 0, 50, 0, 0)
        check(split in remaining)
        weights = data[2]
        check(all(type(t) is int for t in weights))
        scale = 10**8
        upper = dot(weights, rhs + split)
        loss = min(dot(weights, col) - scale * int(x != i or y != 5 - i)
                   for (i, j, x, y), col in zip(states, columns))
        check(0 <= upper - 512 * loss < scale)
        print("split discrepancy bound", upper - 512 * loss, "/", scale)
        remaining.remove(split)
        for blue, cross, red, *_ in remaining:
            check(4 <= blue + 25 - cross + red <= 20)
            check(blue + red <= 6)
            check(blue + cross + red <= 25)
        print("nonstandard profiles left", len(remaining))


if __name__ == "__main__":
    main()
