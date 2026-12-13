"""Quadratic row check modulo seven. Python 3.10 or later, no dependencies."""


def count(n):
    size = 1 << n
    weight = [s.bit_count() for s in range(size)]
    # Proper submasks through size two suffice for the quadratic expansion.
    lower = [[u for u in range(s) if u & s == u and weight[u] <= 2]
             for s in range(size)]
    values = [0] * size
    coeff = [0] * size
    counts = [0, 0, 0]

    def visit(s, used):
        if s == size:
            counts[0] += 1
            if used != size - 1:
                return
            counts[1] += 1
            if n >= 6:
                raise ValueError(("Six or more relevant variables", values))
            # Multilinear coefficients of 2^|Y| (R^2 - 1), modulo seven.
            h = [(1 << weight[u]) * (values[u]**2 - 1) for u in range(size)]
            for bit in range(n):
                for u in range(size):
                    if u & (1 << bit):
                        h[u] -= h[u ^ (1 << bit)]
            if any(h[u] % 7 and weight[u] > n - 2 for u in range(size)):
                return
            counts[2] += 1
            if any(coeff[u] not in (0, 1, 4) and weight[u] == 2
                   for u in range(size)):
                raise ValueError(("Unexpected pair coefficient", values))
            return
        total = sum(coeff[u] for u in lower[s]) % 7
        options = (1, 2) if weight[s] < 2 else (1, 2, 4)
        for x in options:
            if weight[s] > 2 and x != total:
                continue
            values[s] = x
            coeff[s] = (x - total) % 7
            visit(s + 1, used | (s if coeff[s] else 0))

    visit(0, 0)
    return counts


if __name__ == "__main__":
    print("n all full accepted")
    for dimension in range(8):
        print(dimension, *count(dimension))
