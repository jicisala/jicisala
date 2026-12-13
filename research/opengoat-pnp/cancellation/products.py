"""Enumerate all possible product lists at masses 8 through 11.

The lemmas behind each filter are given in README.md. No external packages.
"""
from collections import Counter


def partitions(n, choices):
    if n == 0:
        yield ()
    for j, x in enumerate(choices):
        if x <= n:
            for rest in partitions(n-x, choices[j:]):
                yield (x,) + rest


def profile(p):
    units = [x for x in p if x % 3]
    return len(units), units.count(1), sum(x % 9 == 1 for x in units), sum(
        x % 9 == 7 for x in units)


def process(p):
    m, ones, q1, q7 = profile(p)
    if m == 1:
        # At most two exceptional products of magnitude nine.
        return "character"
    if m == 4:
        if q7 < m:
            return "four"
        if 9 in p:
            return "outside +9"
    if m == 7 and any(x % 9 != 4 for x in p if x % 3):
        return "seven"
    if m == 10 and ones:
        if q1 != m:
            return "ten residues"
        return "ten label check"
    if m == 13:
        if (q1, q7) not in [(12, 1), (0, 1)]:
            return "thirteen residues"
        if (q1, q7) == (12, 1):
            return "thirteen label check"
    if m == 16 and (q1, q7) in [(11, 5), (12, 3)]:
        return "sixteen"
    raise ArithmeticError(("Unresolved", p))


def main():
    kept = set()
    for mass in range(8, 12):
        counts = Counter()
        for neg in partitions(mass, [2, 5, 8, 9, 11]):
            for pos in partitions(mass+1, [1, 4, 7, 9, 10]):
                p = tuple(-x for x in neg) + pos
                reason = process(p)
                counts[reason] += 1
                if reason.endswith("label check"):
                    kept.add(p)
        print(mass, sum(counts.values()), dict(sorted(counts.items())))
    expected = {
        (-8,) + (1,)*9,
        (-9,) + (1,)*10,
        (-2, -8) + (1,)*11,
        (-11,) + (1,)*12,
        (-2, -9) + (1,)*12,
    }
    if kept != expected:
        raise ArithmeticError(kept)
    print("Five lists passed to the label checks.")


if __name__ == "__main__":
    main()
