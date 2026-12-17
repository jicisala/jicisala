"""Check caps five and five under parity agreement on pairs and triples.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
See parity23.md and keep this file beside star55.py.
"""
from collections import defaultdict
from itertools import permutations
from star55 import (DEGREES, compatible, lists, mate, quartet_sums,
                    quintets, six_sets)


def states(red):
    # The blue pair graph may be ordered by its degrees.
    for degrees in sorted({tuple(sorted(d)) for d in DEGREES}):
        blue = sum(degrees)//2
        triples = [(4*v+blue-red) % 7 for v in degrees]
        n = sum(triples)//3
        if sum(triples) != 3*n:
            continue
        if tuple(n-z for z in triples) not in DEGREES:
            continue
        delta = tuple((n-blue+v-z) % 7 for v, z in zip(degrees, triples))
        yield blue, n, delta


def combinations_of_counts():
    for red in range(11):
        for blue, n, delta in states(red):
            if any(v == red for v, _, _ in states(blue)):
                yield red, blue, n, delta


def candidates(blue, n):
    table = six_sets()
    for u in lists(5, 4):
        f, g, p, q = quartet_sums(0, u)
        for b in quintets(33, p+27*(n-blue), q+9*(n-blue), sum(v % 2 for v in u)):
            for w in lists(10, 4):
                ff, gg, pp, qq = quartet_sums(1, w)
                for m in range(11):
                    key = ((2-f-ff+6*m+3*n-3*blue) % 63,
                           (32-g-gg-3*m-6*n+3*blue) % 63,
                           (18+p+pp+18*m+54*n-81*blue) % 63,
                           (33+q+qq+18*m+18*n-27*blue) % 63, b)
                    for a in table[key]:
                        f5 = sum(2**v-2 for v in a)+2**b-1
                        residue = (key[0]+f5) % 63
                        x = residue.bit_length()-1
                        if x < 0 or 2**x != residue:
                            raise ArithmeticError("unknown sixth exponent")
                        y = mate(6, x, sum(v % 2 for v in a)+b % 2)
                        if y > 4:
                            raise ArithmeticError("invalid mate")
                        yield u, b, w, m, a, 4-y


def local_lists():
    result = defaultdict(list)
    for x in range(5):
        _, _, p, q = quartet_sums(0, [x])
        for row in lists(4, 4):
            _, _, pp, qq = quartet_sums(1, row)
            odd = x % 2 + sum(v % 2 for v in row)
            for d in range(7):
                for t in range(7):
                    for a in quintets(18, p+pp+9*d+27*t, q+qq+9*d+9*t, odd):
                        result[(x, t), a].append((row, d))
    return result


def records():
    options = local_lists()
    groups = defaultdict(set)
    cases = passed = 0
    for red, blue, n, delta in combinations_of_counts():
        cases += 1
        shifts = sorted(set(permutations(delta)))
        local = 0
        for u, b, w, m, a, target in candidates(blue, n):
            for order in set(permutations(a)):
                if any(u[j] == u[j+1] and order[j] > order[j+1] for j in range(4)):
                    continue
                for t in shifts:
                    labels = tuple(zip(u, t))
                    if compatible(labels, w, m, order, options):
                        groups[red, blue, u, b].add(target)
                        local += 1
        print(red, blue, n, local, flush=True)
        passed += local
    print("cases records groups", cases, passed, len(groups))
    if (cases, passed, len(groups)) != (16, 137, 31):
        raise ArithmeticError("unexpected totals")
    return groups


def main():
    groups = records()
    kept = []
    for (r, l, u, b), targets in groups.items():
        for (l2, r2, v, c), rev in groups.items():
            if (r, l) != (r2, l2):
                continue
            if mate(5, b, sum(t % 2 for t in u)) != 5-c:
                continue
            if mate(5, c, sum(t % 2 for t in v)) != 5-b:
                continue
            if set(v) <= targets and set(u) <= rev:
                kept.append((r, l, u, b, v, c))
    print("surviving pairs", kept)
    if kept != [(0, 0, (0,)*5, 0, (0,)*5, 0)]:
        raise ArithmeticError("unexpected survivors")


if __name__ == '__main__':
    main()
