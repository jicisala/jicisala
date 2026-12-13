"""Exact node search and independent checks for heights.md (Python 3.10+)."""
from fractions import Fraction
from math import lcm, prod


def check(condition):
    if not condition:
        raise ValueError("Rank interpolation check failed")


# Degree, height cap, active-coordinate cap, and one sharpness witness.
# A witness comprises its dimension and its interpolation nodes.
CASES = [
    (6, 14, 5017, 14, (0, 1, 2, 3, 5, 9, 13)),
    (7, 17, 14385, 17, (0, 1, 2, 3, 5, 7, 11, 16)),
    (8, 21, 41053, 43, (0, 1, 2, 3, 5, 8, 13, 39, 42)),
    (9, 25, 110769, 49, (0, 1, 2, 3, 5, 7, 11, 16, 45, 48)),
    (10, 29, 287061, 55, (0, 1, 2, 3, 4, 6, 9, 13, 18, 51, 54)),
    (11, 34, 744067, 67, (0, 1, 2, 3, 4, 6, 8, 11, 16, 53, 63, 66)),
    (12, 38, 1819884, 71, (0, 1, 2, 3, 4, 5, 7, 10, 13, 18, 24, 67, 70)),
]


def cap(k, h):
    return (1 << min(k, h)) - 1


def upper_bound(k, h):
    return min((2 << k)-2, (2 << h)-1)


def search(a, m, h):
    """Propose interpolation nodes. The resulting bound is rechecked below."""
    nodes = [(m-1)*i//a for i in range(a+1)]
    while True:
        den = [prod(j-i for i in nodes if i != j) for j in nodes]
        scale = lcm(*den)
        coefs = [scale//d * upper_bound(j, h) if d > 0 else 0
                 for j, d in zip(nodes, den, strict=True)]

        def value(k):
            # Only evaluated off the interpolation nodes.
            numerator = prod(k-i for i in nodes)
            return sum(c*(numerator//(k-i))
                       for c, i in zip(coefs, nodes, strict=True))

        if value(m) < scale*2*((2 << h)-1):
            return nodes
        worst, chosen = 0, None
        for k in range(m):
            if k in nodes:
                continue
            t = value(k)
            bad = max(-t, t-scale*upper_bound(k, h))
            if bad > worst:
                worst, chosen, upper = bad, k, t > 0
        check(chosen is not None)
        # Exchange with an adjacent node of the same interpolation sign.
        i = next((i for i, j in enumerate(nodes) if j > chosen), a+1)
        if i == a+1 or (den[i] > 0) != upper:
            i -= 1
        check(i >= 0 and (den[i] > 0) == upper)
        nodes[i] = chosen


def weight(k, j, nodes):
    return prod(Fraction(k-i, j-i) for i in nodes if i != j)


def valid(a, m, nodes):
    check(len(nodes) == a+1 and len(set(nodes)) == a+1)
    check(all(0 <= k < m for k in nodes))


def certify(a, h, m, nodes):
    valid(a, m, nodes)
    bound = sum(max(0, weight(m, j, nodes))*upper_bound(j, h) for j in nodes)
    check(bound < 2*((2 << h)-1))


def witness(a, h, m, nodes):
    valid(a, m, nodes)
    check(h <= m <= 2*a*a)

    def polynomial(k):
        return sum(weight(k, j, nodes)*cap(j, h-1)
                   for j in nodes if weight(m, j, nodes) > 0)

    for k in range(m):
        check(0 <= polynomial(k) <= cap(k, h-1))
    check(polynomial(m) >= (1 << h)-1)


if __name__ == "__main__":
    print("degree height active dimensions_checked witness_dimension")
    for a, h, n, t, j in CASES:
        for m in range(h+1, 2*a*a+1):
            certify(a, h, m, search(a, m, h))
        witness(a, h, t, j)
        check((1 << a)*a*h*h//(h+1) == n)
        print(a, h, n, 2*a*a-h, t, flush=True)
