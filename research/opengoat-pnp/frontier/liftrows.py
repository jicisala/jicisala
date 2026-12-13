"""Classify quadratic F_7 rows with vanishing low reciprocal coefficients.
Use Python 3.10 or later. No third-party dependencies.
"""


def reciprocal_coefficients(row, n):
    """Coefficients of R^2-1 in y_i=1-x_i/2."""
    coeff = [(x*x - 1) % 7 for x in row]
    for i in range(n):
        bit = 1 << i
        for s in range(1 << n):
            if s & bit:
                continue
            a, b = coeff[s], coeff[s | bit]
            coeff[s], coeff[s | bit] = (2*b - a) % 7, (2*a - 2*b) % 7
    return coeff


def count(n):
    size = 1 << n
    weight = [s.bit_count() for s in range(size)]
    lower = [[t for t in range(s) if t & s == t and weight[t] <= 2]
             for s in range(size)]
    row = [0] * size
    coeff = [0] * size
    counts = [0, 0, 0]
    expected = {0: ([1], 0),
                3: ([2, 1, 1, 4, 1, 4, 4, 4], 4),
                4: ([2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 2, 4], 3)}

    def full_row():
        counts[1] += 1
        if n >= 6:
            raise ValueError(("Too many relevant bits", row))
        for multiplier in (1, 2, 4):
            values = [(multiplier*x) % 7 for x in row]
            q = reciprocal_coefficients(values, n)
            if any(q[s] for s in range(size) if weight[s] <= 1):
                continue
            counts[2] += 1
            if n not in expected or expected[n][0] != values:
                raise ValueError(("Unexpected row", values))
            if any(q[s] != expected[n][1] for s in range(size) if weight[s] == 2):
                raise ValueError(("Unexpected quadratic coefficient", values, q))

    def visit(s, used):
        if s == size:
            counts[0] += 1
            if used == size - 1:
                full_row()
            return
        predicted = sum(coeff[t] for t in lower[s]) % 7
        if weight[s] > 2:
            if predicted in (1, 2, 4):
                row[s] = predicted
                visit(s + 1, used)
            return
        for value in ((1,) if s == 0 else (1, 2, 4)):
            row[s] = value
            coeff[s] = (value - predicted) % 7
            visit(s + 1, used | (s if coeff[s] else 0))

    visit(0, 0)
    return counts


if __name__ == "__main__":
    print("bits normalized full survivors")
    for dimension in range(8):
        print(dimension, *count(dimension))
