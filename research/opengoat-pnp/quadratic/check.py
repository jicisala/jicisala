"""Exhaustive checks for degree-two divisors on Boolean cubes. Python 3.10+."""

from itertools import combinations, product


def require(condition, details):
    if not condition:
        raise ArithmeticError(details)


def quadratic_tables(n, a):
    """Yield all power-valued quadratic F with the first a singletons doubled."""

    def extend(values, k):
        if k == n:
            yield tuple(values)
            return

        # Adding variable k changes F by a linear polynomial. Every possible
        # pair value determines a unique coefficient in that polynomial.
        linear = int(k < a)
        choices = [tuple(p - values[1 << i] - linear for p in (1, 2, 4))
                   for i in range(k)]
        for row in product(*choices):
            delta = [linear]
            for mask in range(1, 1 << k):
                low = mask & -mask
                d = delta[mask ^ low] + row[low.bit_length() - 1]
                v = values[mask] + d
                if v <= 0 or v & (v - 1) or v > (2 << mask.bit_count()):
                    break
                delta.append(d)
            else:
                upper = [v + d for v, d in zip(values, delta)]
                yield from extend(values + upper, k + 1)

    yield from extend([1], 0)


def quotient(values):
    return [(1 << mask.bit_count()) // v for mask, v in enumerate(values)]


def has_cap(values, n, degree):
    """Compute every coefficient by Boolean Möbius inversion."""
    coeff = list(values)
    for i in range(n):
        bit = 1 << i
        for mask in range(1 << n):
            if mask & bit:
                coeff[mask] -= coeff[mask ^ bit]
    return all(mask.bit_count() <= degree or c == 0
               for mask, c in enumerate(coeff))


def signed_sums(values, n):
    """Independently evaluate the n+1 equations for degree at most n-2."""
    signed = [(-1) ** mask.bit_count() * v for mask, v in enumerate(values)]
    yield sum(signed)
    for i in range(n):
        yield sum(v for mask, v in enumerate(signed) if not mask & (1 << i))


def verify_exceptions():
    """Reconstruct the three exceptional coefficient patterns directly."""
    cycle = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
    cases = [
        ("pentagon", 5, 5, lambda i, j: -2 if (i, j) in cycle else 1,
         [1, 5, 25, 50, 40, 32]),
        ("matching", 4, 2, lambda i, j: {(0, 1): -1, (0, 2): -1,
                                         (1, 3): -1, (2, 3): 1}.get((i, j), 0),
         [1, 6, 16, 24, 16]),
        ("complete", 5, 2, lambda i, j: -1 if i < 2 <= j else 1,
         [1, 8, 31, 62, 64, 32]),
    ]
    for name, n, a, edge, expected in cases:
        totals = []
        for size in range(n + 1):
            total = 0
            for subset in combinations(range(n), size):
                f = 1 + sum(i < a for i in subset)
                f += sum(edge(i, j) for i, j in combinations(subset, 2))
                require(f > 0 and 2**size % f == 0, (name, subset, f))
                total += 2**size // f
            totals.append(total)
        require(totals == expected, (name, totals))
        alt = sum((-1)**j * v for j, v in enumerate(totals))
        require(alt != 0, name)
        print(f"{name:10} G by size {totals}, alternating sum {alt}")


def main():
    verify_exceptions()
    print()
    print(" n   quadratic F   inside bounds   both degree caps")
    total = bounded = winners = 0
    for n in range(2, 10):
        count = inside = passed = 0
        for a in range(n + 1):
            for values in quadratic_tables(n, a):
                count += 1
                inside += int(a <= 5 and n - a <= 3 + a // 3)
                require(has_cap(values, n, 2), (n, a, values))
                g = quotient(values)
                accepted = has_cap(g, n, n - 2)
                require(accepted == (not any(signed_sums(g, n))), (n, a, values))
                if accepted:
                    expected = tuple(1 << (x & 3).bit_count() for x in range(1 << n))
                    require(a == 2 and values == expected, (n, a, values))
                    passed += 1
        require(passed == 1, (n, passed))
        print(f"{n:2} {count:13} {inside:15} {passed:18}")
        total += count
        bounded += inside
        winners += passed
    print(f"all {total:12} {bounded:15} {winners:18}")


if __name__ == "__main__":
    main()
