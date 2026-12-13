"""Thirteen frequencies in dimension four, with no extra frequency.

Python 3.10 or later. All arithmetic is integral. The common subset
tests are also used by eleven.py.
"""

from collections import Counter
from itertools import product


Z = range(16)
ORIGINS = (0, 3, 4)


def chi(d, z):
    return (-1) ** (d & z).bit_count()


def spectrum(origin):
    """Return the sign table, Walsh numerators and missing frequencies."""
    f = [-1 if (z ^ origin) in (0, 1, 2) else 1 for z in Z]
    if f[0] < 0:
        f = [-v for v in f]
    q = [sum(f[z] * chi(d, z) for z in Z) // 2 for d in Z]
    if abs(q[0]) != 5 or Counter(map(abs, q)) != {1: 12, 3: 3, 5: 1}:
        raise ArithmeticError("Unexpected spectrum")
    return f, q, [d for d in Z if abs(q[d]) == 3]


def extend(f, residue, sums, signs, label, orientation):
    """Append a coordinate and test every newly formed subset."""
    size = len(sums)
    new_sums = sums + [x ^ label for x in sums]
    new_signs = signs + [
        orientation * t * f[x % 16] * f[(x ^ label) % 16]
        for x, t in zip(sums, signs)
    ]
    for mask in range(size, 2 * size):
        remaining = mask
        changes = 0
        while remaining:
            bit = remaining & -remaining
            changes += new_signs[mask] != new_signs[mask ^ bit]
            remaining ^= bit
        h = (4 * (changes + residue[new_sums[mask]]) +
             3 * (new_signs[mask] < 0)) % 6
        if h > mask.bit_count():
            return None
    return new_sums, new_signs


def bases(f, residue, labels, dimension):
    """Enumerate independent oriented labels ordered by four-bit part."""
    def visit(basis, sums, signs):
        if len(basis) == dimension:
            yield basis, sums, signs
            return
        for v in labels:
            if v in sums or (basis and v % 16 <= basis[-1][0] % 16):
                continue
            for a in (-1, 1):
                trial = extend(f, residue, sums, signs, v, a)
                if trial is not None:
                    yield from visit(basis + [(v, a)], *trial)

    yield from visit([], [0], [1])


def allowed(f, residue, labels, basis, sums, signs):
    """Existing coordinates and all orientations passing the extension test."""
    return set(basis) | {
        (v, a) for v in labels for a in (-1, 1)
        if extend(f, residue, sums, signs, v, a) is not None
    }


def profiles(missing, directions):
    """Test all 64 representatives, including zeros and equalities."""
    for mag in product(range(4), repeat=3):
        weights = [s * m for s, m in zip(directions, mag)]
        values = [sum(w * chi(d, v) for w, d in zip(weights, missing))
                  for v in Z]
        required = {(v, 1 if values[v] > 0 else -1)
                    for v in Z if v and values[v]}
        yield mag, values, required


def check(origin):
    f, q, missing = spectrum(origin)
    small = [d for d in Z if abs(q[d]) == 1]
    optional = [None] + list(product(small, (-1, 1)))
    counts = [0] * 5
    for signs in product((-1, 1), repeat=4):
        directions = [1 if s * q[d] > 0 else -1
                      for d, s in zip(missing, signs)]
        tests = list(profiles(missing, directions))
        for star in optional:
            counts[0] += 1
            residue = []
            for z in Z:
                g = signs[3] + sum(s * chi(d, z) for d, s in zip(missing, signs))
                if star is not None:
                    g += star[1] * chi(star[0], z)
                residue.append(f[z] * g % 3)
            if residue[0]:
                continue
            counts[1] += 1
            labels = [v for v in Z if v and not residue[v]]
            for basis, sums, t in bases(f, residue, labels, 4):
                counts[2] += 1
                possible = allowed(f, residue, labels, basis, sums, t)
                for mag, values, required in tests:
                    if not required <= possible:
                        continue
                    if any(a * values[v] <= 0 and (v, -a) not in possible
                           for v, a in basis):
                        continue
                    if any(mag):
                        counts[3] += 1
                    else:
                        counts[4] += 1
                        if not any(residue[z] for z in sums):
                            raise ArithmeticError("Possible paired basis")
    if counts[3]:
        raise ArithmeticError("Possible nonzero imbalance")
    return counts


if __name__ == "__main__":
    print("origin formulas at_zero bases nonzero zero")
    for origin in ORIGINS:
        print(origin, *check(origin))
