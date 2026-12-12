"""Exact checks of the coefficient formulas for MathOverflow 413703.

Run with Python 3.9 or later. No third-party packages or network required.
The reference calculation multiplies the original signed linear factors.
"""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod


def rise(x, r):
    return prod((x + j for j in range(r)), start=F(1))


def multi(v):
    return factorial(sum(v)) // prod(map(factorial, v))


def require_equal(found, expected, context):
    if found != expected:
        raise ArithmeticError((context, found, expected))


def four(v):
    """The coefficient for Q_4^k, with sum(v) = 4k."""
    if len(v) != 4 or min(v) < 0 or sum(v) % 4 or not sum(v):
        raise ValueError(v)
    return _four(tuple(sorted(v, reverse=True)))


@cache
def _four(v):
    n, largest = sum(v), v[0]
    k, u = n // 4, F(1 - n, 2)
    h, s = u - 1, u + k
    # Cancel the longest rising factorial before evaluating the ratio.
    scale = comb(n, largest) * multi(v[1:]) * rise(u + largest, n - largest)
    scale /= prod(rise(u, z) for z in v[1:])
    value = F(0)
    for r in range(min(v) + 1):
        term = rise(h, r) * rise(1 + h/2, r) * rise(-k, r)
        term /= rise(h/2, r) * rise(s, r) * factorial(r)
        value += term * prod(F(rise(-z, r), rise(u + z, r)) for z in v)
    value *= scale
    require_equal(value.denominator, 1, ("integrality", v))
    return int(value)


def subvectors(v):
    return product(*(range(z + 1) for z in v))


def five(v, pair):
    """Convolution for Q_5^t for one choice of merged pair."""
    i, j = pair
    b = v[j]
    nu = tuple(z for h, z in enumerate(v) if h not in pair)
    half = sum(v) // 2
    result = 0
    for beta in subvectors(nu):
        gamma = tuple(x-y for x, y in zip(nu, beta))
        m, l = half - sum(beta), half - sum(gamma)
        if min(m, l) < 0:
            continue
        kernel = sum((-1)**r * comb(2*m, 2*b-r) * comb(2*l, r)
                     for r in range(2*b + 1))
        result += kernel * four((m,) + beta) * four((l,) + gamma)
    return result


@cache
def log_coefficient(n, mu):
    """Euler derivative of the general exponential formula, with N = n."""
    if not sum(mu):
        return 1
    total = 0
    for beta in subvectors(mu):
        if any(beta):
            rem = tuple(sorted(x-y for x, y in zip(mu, beta)))
            total += multi(tuple(2*z for z in beta)) * log_coefficient(n, rem)
    value, remainder = divmod(-n * total, sum(mu))
    require_equal(remainder, 0, ("log recurrence", n, mu))
    return value


def direct(d, power):
    """Multiply all factors of Q_d^power over the integers.

    Pack exponents as base-(degree+1) digits. No carry is possible.
    Terms with zero coefficients are removed after each multiplication.
    """
    base = power * 2**(d-1) + 1
    steps = [base**i for i in range(d)]
    poly = {0: 1}
    for _ in range(power):
        for signs in product((-1, 1), repeat=d-1):
            out = {}
            for delta, sign in zip(steps, signs + (1,)):
                for key, value in poly.items():
                    pos = key + delta
                    out[pos] = out.get(pos, 0) + sign * value
            poly = {p: c for p, c in out.items() if c}
    return poly, steps


def vectors(total, length):
    if length == 1:
        yield (total,)
    else:
        for z in range(total + 1):
            for rest in vectors(total-z, length-1):
                yield (z,) + rest


def check(d, power):
    n = power * 2**(d-2)
    poly, steps = direct(d, power)
    count = 0
    for v in vectors(n, d):
        count += 1
        key = sum(2*z*s for z, s in zip(v, steps))
        observed = poly.pop(key, 0)
        require_equal(log_coefficient(n, tuple(sorted(v[:-1]))), observed,
                      ("general", d, power, v))
        if d == 4:
            require_equal(four(v), observed, ("four", power, v))
        if d == 5 and tuple(sorted(v)) == v:
            # Every permutation class, every unordered pair.
            for pair in combinations(range(5), 2):
                require_equal(five(v, pair), observed, ("five", power, v, pair))
    require_equal(len(poly), 0, ("unexpected monomials", d, power))
    require_equal(count, comb(n+d-1, d-1), ("count", d, power))
    print(f"Q_{d}^{power}: {count} ordered tuples OK", flush=True)
    return count


if __name__ == "__main__":
    cases = [(3, 1)] + [(4, k) for k in range(1, 9)] + [(5, 1), (5, 2), (6, 1)]
    total = sum(check(d, p) for d, p in cases)
    big = (4083, 6, 4, 3)
    expected = -841854147465097693828672676093256048820224
    require_equal(four(big), expected, "Mathematica Stack Exchange 263153")
    require_equal(log_coefficient(4096, (3, 4, 6)), expected, "large log check")
    print(f"{total} ordered tuples OK. Large example: {four(big)}")
