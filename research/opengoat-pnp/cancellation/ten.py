"""Exact finite cases for ten frequencies at negative mass eight."""
from fractions import Fraction
from itertools import combinations, product

Z = range(16)


def chi(d, v):
    return (-1)**bin(d & v).count("1")


def independent(vectors):
    span = {0}
    for v in vectors:
        if v in span:
            return False
        span |= {u ^ v for u in span}
    return True


def kernel(matrix, n):
    """Return None for full rank, a generator for nullity one."""
    rows = [list(map(Fraction, row)) for row in matrix]
    pivots = []
    for j in range(n):
        h = len(pivots)
        i = next((i for i in range(h, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[h], rows[i] = rows[i], rows[h]
        rows[h] = [x / rows[h][j] for x in rows[h]]
        for k, row in enumerate(rows):
            if k != h and row[j]:
                rows[k] = [x - row[j]*y for x, y in zip(row, rows[h])]
        pivots.append(j)
    free = sorted(set(range(n)) - set(pivots))
    if not free:
        return None
    if len(free) != 1:
        raise ValueError("Nullity exceeds one")
    j = free[0]
    return [1 if i == j else -rows[pivots.index(i)][j] for i in range(n)]


def check(origin):
    f = [-1 if (z ^ origin) in (0, 1, 2, 4, 8) else 1 for z in Z]
    q = [sum(f[z]*chi(d, z) for z in Z)//2 for d in Z]
    missing = [d for d in Z if abs(q[d]) == 3]
    small = [d for d in Z if abs(q[d]) == 1]
    if len(missing) != 6 or len(small) != 10:
        raise ValueError("Unexpected spectrum")
    counts = [0]*5
    for term in [None] + list(product(small, (-1, 1))):
        for signs in product((-1, 1), repeat=6):
            counts[0] += 1
            E = []
            for z in Z:
                h = sum(s*chi(d, z) for d, s in zip(missing, signs))
                if term is not None:
                    star, sign = term
                    h += sign*q[star]*chi(star, z)
                E.append((f[z]*h) % 3)
            if E[0]:
                continue
            counts[1] += 1
            labels = [z for z in Z if z and not E[z]]
            bases = [B for B in combinations(labels, 4) if independent(B)]
            if not bases:
                continue
            counts[2] += 1
            matrix = [[chi(d, z) for d in missing] for z in Z if E[z]]
            u = kernel(matrix, 6)
            if u is None:
                counts[3] += 1
            else:
                counts[4] += 1
                test = [x*s*q[d] for x, s, d in zip(u, signs, missing)]
                if not min(test) < 0 < max(test):
                    raise ValueError("Possible nonzero imbalance")
            for B in bases:
                if all(not E[v ^ w] and f[v ^ w] == f[v]*f[w]
                       for v, w in combinations(B, 2)):
                    raise ValueError("Possible paired basis")
    return counts


if __name__ == "__main__":
    print("origin cases at_zero spanning rank6 rank5")
    for origin in (7, 15):
        print(origin, *check(origin))
