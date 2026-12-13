"""Exact six-vertex test for the first-discrepancy theorem. Python 3.10+."""

from collections import Counter
from itertools import combinations

vertices = tuple(range(6))
triples = list(combinations(vertices, 3))
fours = list(combinations(vertices, 4))
fives = list(combinations(vertices, 5))


def weight(i, j):
    if i // 3 == j // 3:
        return 4
    return -2 if i % 3 == j % 3 else -3


def pair_sum(s):
    return sum(weight(i, j) for i, j in combinations(s, 2))


def addends(n):
    """All possible first terms of n = power of two + power of two."""
    if n < 2 or n.bit_count() > 2:
        return ()
    if n.bit_count() == 1:
        return (n // 2,)
    low = n & -n
    return low, n - low


def first_from_difference(n):
    """All possible first terms of second - first = n, for nonzero n."""
    if not n:
        raise ArithmeticError("A zero difference needs separate treatment")
    low = abs(n) & -abs(n)
    high = low + abs(n)
    if high.bit_count() != 1:
        return ()
    return (low if n > 0 else high,)


def main():
    d = {s: pair_sum(s) for s in triples + fours + fives}
    choices = {s: tuple(u - (4 + d[s]) for u in addends(3 * (4 + d[s])))
               for s in triples}
    if any(len(options) != 2 for options in choices.values()):
        raise ArithmeticError(choices)

    # A four-set becomes testable as soon as its last triple is assigned.
    events = {s: [] for s in triples}
    for c in fours:
        parts = tuple(combinations(c, 3))
        events[max(parts)].append((c, parts))
    five_tests = [(c, tuple(combinations(c, 3)), tuple(combinations(c, 4)))
                  for c in fives]
    e, g = {}, {}
    after_four = 0
    histogram = Counter()

    def extend(index):
        nonlocal after_four
        if index == len(triples):
            after_four += 1
            for c, ts, qs in five_tests:
                s = 36 + 9*d[c] - 3*sum(e[t] for t in ts) + 3*sum(g[q] for q in qs)
                if not addends(s):
                    return
            histogram[sum(e.values())] += 1
            return
        t = triples[index]
        for value in choices[t]:
            e[t] = value
            for c, parts in events[t]:
                total = sum(e[v] for v in parts)
                first = first_from_difference(3 * (4 + d[c] - total))
                if not first:
                    break
                g[c] = first[0] - 4 - d[c] - total
            else:
                extend(index + 1)

    extend(0)
    print("Assignments before the four-set tests", 2**len(triples))
    print("Assignments after the four-set tests", after_four)
    print("Triple sum and count after the five-set tests", sorted(histogram.items()))
    if after_four != 87 or histogram != {8: 4, 38: 6, 40: 2}:
        raise ArithmeticError("Unexpected count")


if __name__ == "__main__":
    main()
