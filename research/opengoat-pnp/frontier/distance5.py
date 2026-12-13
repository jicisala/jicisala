"""Verify a uniform disagreement bound for every five-element split."""
from collections import Counter
import json
from math import comb
from pathlib import Path

from balanced import check, dot, profiles, system


def refine(r, states, columns):
    # r is the size of the intersection of A and the comparison five-set.
    total = Counter()
    for i, j in sorted({(a, b) for a, b, x, y in states}):
        for h in range(i+1):
            for k in range(j+1):
                multiplicity = (comb(r, h) * comb(5-r, i-h)
                                * comb(5-r, k) * comb(r, j-k))
                if multiplicity:
                    total[i, j, h+k] += multiplicity
    check(sum(total.values()) == 512)
    refined = []
    costs = []
    for (i, j, x, y), col in zip(states, columns):
        for z in range(6):
            if not total[i, j, z]:
                continue
            entry = list(col)
            entry.extend(int(t == (i, j, z)) for t in total)
            for factor in range(2):
                for c in range(1, 5):
                    for a in range(5-c):
                        for b in range(5-c-a):
                            def term(u, v, w, l):
                                k = u+v
                                return ((-1)**k * comb(u, a) * comb(v, b)
                                        * comb(l, c) * 2**(k-w if factor else w))

                            entry.append(term(i, j, x, z)
                                         + term(5-i, 5-j, y, 5-z))
            refined.append(entry)
            costs.append(int(x != z) + int(y != 5-z))
    return refined, costs, tuple(total.values()) + (0,)*40


def main():
    base = Path(__file__).with_name("balanced.json")
    data = json.loads(base.read_text())
    states, columns, rhs = system(5)
    candidates = profiles()[5]
    for weights in data[1]:
        bound = 512 * min(dot(weights, col) for col in columns)
        candidates = {s for s in candidates if dot(weights, rhs + s) >= bound}
    check(len(candidates) == 391)
    candidates.remove((0, 25, 0, 0, 0, 0, 50, 0, 50, 0, 0))
    scale = 10**8
    certificates = json.loads(base.with_name("distance5.json").read_text())
    check(len(certificates) == 6)
    for r, family in enumerate(certificates):
        refined, costs, suffix = refine(r, states, columns)
        tests = []
        for w in family:
            check(all(type(t) is int for t in w))
            loss = 512 * max(dot(w, col) - scale * cost
                             for col, cost in zip(refined, costs))
            tests.append((w, loss))
        lower = min(max(dot(w, rhs+s+suffix) - loss for w, loss in tests)
                    for s in candidates)
        threshold = 176 if r == 5 else 196
        print("intersection", r, "lower numerator", lower, "scale", scale)
        check(lower > threshold * scale)


if __name__ == "__main__":
    main()
