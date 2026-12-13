"""Verify the quadratic row lemma for at most five active coordinates.

Run with Python 3.10 or later. Only the standard library is needed.
"""


def invariants(row, n):
    """Mean of w mod 3, constant and linear y-coefficients of R^2-1 mod 7."""
    log4 = {1: 0, 2: -1, 4: 1}
    mean = sum(log4[x] for x in row) * pow(1 << n, -1, 3) % 3

    # Transform one bit at a time from values at x=0,1 to coefficients
    # in y=1-x/2. The line with those two values is a+(b-a)(2-2y).
    coeff = [(x*x - 1) % 7 for x in row]
    for i in range(n):
        bit = 1 << i
        for s in range(1 << n):
            if s & bit:
                continue
            a, b = coeff[s], coeff[s | bit]
            coeff[s], coeff[s | bit] = (2*b - a) % 7, (2*a - 2*b) % 7
    return mean, coeff[0], [coeff[1 << i] for i in range(n)]


def count(n):
    size = 1 << n
    weight = [s.bit_count() for s in range(size)]
    lower = [[t for t in range(s) if t & s == t and weight[t] <= 2]
             for s in range(size)]
    row = [0] * size
    coeff = [0] * size
    counts = [0, 0, 0, 0]

    def full_row():
        counts[1] += 1
        if n >= 6:
            raise ValueError(("Too many relevant bits", row))
        mean, constant, linear = invariants(row, n)
        if mean == constant == 0 and not any(linear):
            counts[2] += 1
            if row != [1] and row != [2, 1, 1, 4, 1, 4, 4, 4]:
                raise ValueError(("Case I", row))
        if mean == 1 and constant == 4:
            # Divide each coefficient by 3 mod 7, allowing only -1,0,1,2.
            entries = [(5*x + 1) % 7 - 1 for x in linear]
            if max(entries, default=0) > 2 or sum(entries) != 2:
                return
            counts[3] += 1
            if (row, entries) not in [([2, 1], [2]), ([1, 1, 1, 4], [1, 1])]:
                raise ValueError(("Case II", row, entries))

    def visit(s, used):
        if s == size:
            counts[0] += 1
            if used == size - 1:
                full_row()
            return
        predicted = sum(coeff[t] for t in lower[s]) % 7
        options = (1, 2) if weight[s] < 2 else (1, 2, 4)
        for value in options:
            if weight[s] > 2 and value != predicted:
                continue
            row[s] = value
            coeff[s] = (value - predicted) % 7
            visit(s + 1, used | (s if coeff[s] else 0))

    visit(0, 0)
    return counts


if __name__ == "__main__":
    print("bits  all  full  I  II")
    for dimension in range(8):
        print(dimension, *count(dimension))
