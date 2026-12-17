"""Local quartic relations for slopes7.md. Python 3.10+.
Published by 宋尚儒 (Shangru Song), 2026-12-17.
OpenAI Codex developed the argument and arithmetic checks.
"""

from itertools import combinations_with_replacement as multisets
from math import comb


def check(test):
    if not test:
        raise AssertionError


H = [33, 18, 12, 12, 18, 33]


def raw(m, x, odd):
    r = m-odd if x % 2 else odd
    y = (x+5-2*r) % 6
    return (2**x + 2**y, 2**(m-x) + 2**(10-m-y))


def discrepancy(m, s, x, odd):
    p, q = raw(m, x, odd)
    return p-H[s], q-H[m-s]


def cube(s, reverse):
    if s in (0, 3) and reverse:
        return discrepancy(3, s, 3-s, 0)
    return 0, 0


def fourth(s, x, reverse):
    odd = (4-s if s % 2 else s)
    if reverse:
        odd += [4, 1, 0, -1, -4][s]
    p, q = discrepancy(4, s, x, odd)
    for j in (0, 3):
        count = comb(s, j)*comb(4-s, 3-j)
        a, b = cube(j, reverse)
        p -= count*a
        q -= count*b
    return p, q


def up(s, reverse):
    # Extensions of an s-red triple in Y. The triple is pure, or RRB.
    x = 3-s if reverse and s in (0, 3) else s
    odd = (3-s if s % 2 else s)
    lower = 3-odd if x % 2 else odd
    a, b = cube(s, reverse)
    for red in multisets(range(5), 5-s):
        for blue in multisets(range(5), 2+s):
            changes = lower + sum((v-x) % 2 for v in red+blue)
            if (changes-5) % 3:
                continue
            p, q = 2*a, 2*b
            for j, row in [(s+1, red), (s, blue)]:
                for v in row:
                    e, d = fourth(j, v, reverse)
                    p += e
                    q += d
            if p % 63 == q % 7 == 0:
                yield red, blue


def down(s):
    # Four or five of a single reversed color in the five-set.
    for palette in [(0, 1), (3, 4)]:
        for row in multisets(palette, 5):
            # For a mixed five-set allow any position for the pure quartet.
            for i in range(5):
                p, q = H[s], H[5-s]
                for j in (0, 3):
                    a, b = cube(j, True)
                    k = comb(s, j)*comb(5-s, 3-j)
                    p += a*k
                    q += b*k
                for pos, v in enumerate(row):
                    pure = pos == i or s in (0, 5)
                    j = (4 if pure else 3) if s >= 4 else (0 if pure else 1)
                    a, b = fourth(j, v, True)
                    p += a
                    q += b
                for x in range(6):
                    a, b = raw(5, x, sum(v % 2 for v in row))
                    if (p-a) % 63 == (q-b) % 7 == 0:
                        yield ''.join(map(str, row)), x


def main():
    for s in (0, 3):
        options = {''.join(map(str, sorted(a+b))) for a, b in up(s, True)}
        check(options == {'0000011', '3344444'})
        print("Up", s, sorted(options))
    for s, expected in [
        (5, {('00001', 0), ('00001', 3), ('11111', 2), ('11111', 3)}),
        (4, {('00001', 1), ('00001', 4), ('33344', 1), ('33344', 2)}),
        (0, {('34444', 2), ('34444', 5), ('33333', 2), ('33333', 3)}),
        (1, {('34444', 1), ('34444', 4), ('00111', 3), ('00111', 4)}),
    ]:
        actual = set(down(s))
        check(actual == expected)
        print("Down", s, sorted(actual))
    for reverse, exponent in [(False, 3), (True, 0)]:
        options = {b for a, b in up(2, reverse) if a == (exponent,)*3}
        check(options == {(2,)*4})
    print("Both RRB lists force four exponents of two")


if __name__ == "__main__":
    main()
