"""Checks for slopes.md. Run with Python 3.10+.
Published by 宋尚儒 (Shangru Song), 2026-12-17.
OpenAI Codex developed the argument and these checks.
"""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement as multisets


def check(test):
    if not test:
        raise AssertionError


def mate(m, x, odd):
    r = odd if x % 2 == 0 else m - odd
    return (x + 5 - 2*r) % 6


def values(m, x, odd):
    """F,G,P,Q in that order. Odd counts odd immediate predecessors."""
    y = mate(m, x, odd)
    f, g = 2**x, 2**(m-x)
    return f, g, f + 2**y, g + pow(2, (10-m-y) % 6)


def deviations(m, s, x, odd):
    h = [33, 18, 12, 12, 18, 33]
    _, _, p, q = values(m, x, odd)
    return (p - h[s] + 31) % 63 - 31, (q - h[m-s] + 31) % 63 - 31


def local_tables():
    for x in (1, 2):
        check(deviations(2, 0, x, 0) == (-27, -9))
        check(deviations(2, 2, 2-x, 2) == (-9, -27))
        for o, d in enumerate((-36, -3, -15, -36)):
            check(sum(deviations(3, 0, x, o)) == d)
        for s in (1, 2):
            check(sum(deviations(3, s, x, 2)) == 0)
            check(sum(deviations(3, s, x, 3)) == -21)
    for x, d in enumerate([(0, 0), (-30, -6), (-27, -9), (-21, 21)]):
        check(deviations(3, 0, x, 0) == d)
        check(deviations(3, 3, 3-x, 0) == d[::-1])
    for o, row in [(2, [(6, -6), (0, 0)]), (3, [(-9, -12), (-6, -15)])]:
        for x, d in enumerate(row, 1):
            check(deviations(3, 2, x, o) == d)

    for size, expected in [(6, [0, 3, 6, 12]), (7, [0, 6, 0, 15])]:
        edges = set(combinations(range(size), 2))
        if size == 6:
            edges.update((i, 6 + i//3) for i in range(6))
        for v in range(size):
            counts = [0]*4
            for t in combinations(range(8), 3):
                if v in t:
                    counts[sum(e in edges for e in combinations(t, 2))] += 1
            check(counts == expected)
    print("Local tables and incidence counts verified")


def totals(rows):
    return tuple(map(sum, zip(*rows)))


def odds(row):
    return sum(x % 2 for x in row)


def all_rows(rank, length):
    for row in multisets(range(rank+1), length):
        yield row, totals(values(rank, x, 4 if rank == 4 else 0) for x in row)


def low_sums(blues, reds, marked):
    """The sums on layers 3,2,1,0 for the six-set or one of its five-sets."""
    from math import comb
    a, b = comb(blues, 3), comb(blues, 2)
    third = totals([values(3, 1, 0)] * marked + [values(3, 3, 0)] * (a-marked)
                   + [values(3, 1, 2)] * (b*reds))
    second = totals([values(2, 0, 0)] * b + [values(2, 1, 1)] * (blues*reds))
    first = totals([values(1, 0, 0)] * blues + [values(1, 1, 0)] * reds)
    return zip(third, second, first, values(0, 0, 0))


def candidates(u):
    """All solutions of the four six-set congruences at histogram level."""
    offsets = [(a-b+c-d if j < 2 else -2*a+3*b-4*c+5*d)
               for j, (a, b, c, d) in enumerate(low_sums(5, 1, u))]
    table = defaultdict(list)
    for fives, (a, b, _, _) in all_rows(5, 6):
        for x in range(6):
            if mate(6, x, odds(fives)) > 4:
                continue
            f, g, p, q = values(6, x, odds(fives))
            key = (a + offsets[0] - f, b + offsets[1] - g,
                   p - offsets[2], q - offsets[3])
            table[tuple(v % 63 for v in key)].append((fives, x))
    for fours, sums in all_rows(4, 15):
        for fives, x in table.get(tuple(v % 63 for v in sums), ()):
            yield fours, fives, x


def allowed_rows(blues, reds, marked):
    offsets = [-a+b-c+d for a, b, c, d in low_sums(blues, reds, marked)]
    result = defaultdict(list)
    for fours, (_, _, a, b) in all_rows(4, 5):
        for x in range(6):
            _, _, p, q = values(5, x, odds(fours))
            if (p-a-offsets[2]) % 63 == (q-b-offsets[3]) % 63 == 0:
                result[x].append(Counter(fours))
    return result


def compatible(fours, fives, pure, mixed):
    """Try every position for the pure five-set, consuming each four twice."""
    def visit(xs, remaining):
        if not xs:
            return not remaining
        options = pure if len(xs) == 6 else mixed
        return any(row <= remaining and visit(xs[1:], remaining-row)
                   for row in options[xs[0]])

    return any(visit((x,)+fives[:i]+fives[i+1:], Counter(fours+fours))
               for i, x in enumerate(fives))


def main():
    local_tables()
    for u, expected in [(0, 43), (5, 53), (10, 56)]:
        pure = allowed_rows(5, 0, u)
        mixed = allowed_rows(4, 1, 2*u//5)
        cases = list(candidates(u))
        survivors = sum(compatible(a, b, pure, mixed) for a, b, _ in cases)
        print(f"u={u}    six-set candidates={len(cases)}    survivors={survivors}")
        check(len(cases) == expected and survivors == 0)


if __name__ == "__main__":
    main()
