"""Finite row tests for lifting a modular split of residual degree four.
Python 3.10+, standard library only. All polynomial coefficients are modulo 7.
"""

from functools import lru_cache

A_ROWS = range(16)
BASE = tuple(2**s.bit_count() % 7 for s in A_ROWS)
LOWER = [tuple(t for t in range(s) if t & s == t) for s in A_ROWS]


def require(condition, info):
    if not condition:
        raise ArithmeticError(info)


@lru_cache(None)
def extensions(cap, j, previous):
    """Rows J(.,Y) whose difference from previous has A-degree <= cap-j."""
    if j > cap:
        return (previous,) if all(v in (1, 2, 4) for v in previous) else ()
    row, coeff = [0]*16, [0]*16
    results = []

    def visit(s):
        if s == 16:
            results.append(tuple(row))
            return
        a = s.bit_count()
        value = (previous[s] + sum(coeff[t] for t in LOWER[s])) % 7
        choices = (1, 2, 4)
        if cap == 3 and a + j <= 3:
            choices = tuple(2**q % 7 for q in range(a % 2, a+j+1, 2))
        for v in choices:
            if a + j > cap and v != value:
                continue
            row[s], coeff[s] = v, (v - value) % 7
            visit(s + 1)

    visit(0)
    return tuple(results)


def quotient_ok(rows):
    """Two B bits. Check K - z_B has degree at most 1."""
    coeff = [(2**y.bit_count() * (BASE[u] * pow(rows[y][u], -1, 7) - 1)) % 7
             for y in range(4) for u in A_ROWS]
    for bit in (1, 2, 4, 8, 16, 32):
        for mask in range(64):
            if mask & bit:
                coeff[mask] -= coeff[mask ^ bit]
    return all(mask.bit_count() <= 1 or c % 7 == 0 for mask, c in enumerate(coeff))


def check(cap, bmax):
    rows = [None]*(1 << bmax)
    differences = [None]*len(rows)
    counts, maxima = [0]*(bmax+1), [0]*(bmax+1)
    survived = 0

    def visit(y, used):
        nonlocal survived
        if y and (y & (y-1)) == 0:
            n = y.bit_length()-1
            counts[n] += 1
            maxima[n] = max(maxima[n], used.bit_count())
            if cap == 3 and n == 2 and quotient_ok(rows):
                require(all(row == BASE for row in rows[:4]), rows[:4])
                survived += 1
            if cap == 3 and n >= 3:
                require(used.bit_count() <= 2, rows[:y])
            if cap == 2 and n == 2:
                require(used.bit_count() <= 1, rows[:y])
            if n == bmax:
                return

        # differences[t] is the coefficient function of x_t in J - z_A,
        # with only the B bits expanded. The proper subsets are already known.
        previous = tuple((BASE[u] + sum(differences[t][u] for t in LOWER[y])) % 7
                         for u in A_ROWS)
        for row in extensions(cap, y.bit_count(), previous):
            rows[y] = row
            diff = tuple((v-w) % 7 for v, w in zip(row, previous))
            differences[y] = diff
            visit(y+1, (used | y) if any(diff) else used)

    visit(0, 0)
    print("Degree cap on J - z_A", cap)
    print("B bits    tables    max relevant B bits")
    for n, (count, maximum) in enumerate(zip(counts, maxima)):
        print(f"{n:6} {count:9} {maximum:22}")
    if cap == 3:
        require(survived == 1, survived)
        print("Two-bit rows passing the quotient test", survived)


if __name__ == "__main__":
    check(3, 4)
    check(2, 2)
