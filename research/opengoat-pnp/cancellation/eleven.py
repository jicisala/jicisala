"""Thirteen frequencies in dimension four and an extra product of -9.

Run with Python 3.10 or later in the same directory as trio.py.
"""

from itertools import combinations, product

from trio import ORIGINS, Z, allowed, bases, chi, spectrum


def full_rank(rows):
    """A three-column integer matrix has rank three iff a minor is nonzero."""
    for (a, b, c), (d, e, f), (g, h, i) in combinations(rows, 3):
        if a * (e*i - f*h) - b * (d*i - f*g) + c * (d*h - e*g):
            return True
    return False


def check(origin):
    f, _, missing = spectrum(origin)
    counts = [0] * 5
    for signs in product((-1, 1), repeat=4):
        counts[0] += 1
        g = [(signs[3] + sum(s * chi(d, z) for d, s in zip(missing, signs))) % 3
             for z in Z]
        if not g[0]:
            continue
        counts[1] += 1
        # The singleton condition determines bit four from bits zero to three.
        labels = [z + 16 * (g[z] != g[0]) for z in Z if z and g[z]]
        residue = [
            f[v % 16] * (g[v % 16] - (-1) ** (v // 16) * g[0]) % 3
            for v in range(32)
        ]
        # The exceptional frequency has cardinality a.
        extra = [8 * (d == 0) - sum(chi(d, v % 16) for v in labels if v >= 16)
                 for d in missing]
        for basis, sums, t in bases(f, residue, labels, 5):
            counts[2] += 1
            possible = allowed(f, residue, labels, basis, sums, t)
            present = {v % 16 for v, _ in possible}
            rows = [[chi(d, z) for d in missing]
                    for z in Z if z and z not in present]
            if full_rank(rows + [extra]):
                counts[3] += 1
                if any((v, -a) not in possible for v, a in basis):
                    counts[4] += 1
    if not counts[2] == counts[3] == counts[4]:
        raise ArithmeticError("Unresolved basis")
    return counts


if __name__ == "__main__":
    print("origin formulas at_zero bases rank3 rejected")
    for origin in ORIGINS:
        print(origin, *check(origin))
