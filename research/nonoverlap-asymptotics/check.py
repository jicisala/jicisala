"""Offline checks for the code-size bounds. Run with Python 3.9 or newer.

All enumeration and comparisons use integers or rational arithmetic. Floating
point is used only to display densities and scaled deviations. The finite
tests illustrate the results. Their proofs are in the accompanying notes.
"""
from collections import deque
from fractions import Fraction as F
from math import e, log, isqrt


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digit_split(q, n):
    """Digits of floor((1 - q/((q-1)n)) q^m), q^m >= n^2 minimal."""
    power = 1
    m = 0
    while power < n * n:
        m += 1
        power *= q
    denominator = (q - 1) * n
    value = (denominator - q) * power // denominator
    digits = [0] * m
    for i in reversed(range(m)):
        value, digits[i] = divmod(value, q)
    check(value == 0 and 1 <= digits[0] < q and m < n, "bad digit split")
    return tuple(digits)


def size(q, n, left):
    """Integer split recurrence. Only the most recent len(left) counts matter."""
    check(0 < len(left) < n and 0 < left[0] < q, "initial split")
    sparse = [(j, x) for j, x in enumerate(left, 1) if x]
    right = deque([q - left[0]], maxlen=len(left))
    for i in range(2, n + 1):
        c = sum(x * right[-j] for j, x in sparse if j < i)
        chosen = left[i - 1] if i <= len(left) else 0
        check(0 <= chosen <= c, "infeasible split")
        right.append(c - chosen)
    return right[-1]


def words(q, n, left):
    """Materialize a small code, checking disjoint unions and all proper cuts."""
    L, R = [()], [()]
    for i in range(1, n + 1):
        if i == 1:
            pool = [(x,) for x in range(q)]
        else:
            pool = [x + y for j in range(1, i) for x in L[j] for y in R[i-j]]
        check(len(pool) == len(set(pool)), "duplicate concatenation")
        if i < n:
            split = left[i-1] if i <= len(left) else 0
            check(0 <= split <= len(pool), "invalid partition")
            L.append(pool[:split])
            R.append(pool[split:])
    for j in range(1, n):
        check({w[:j] for w in pool}.isdisjoint({w[-j:] for w in pool}), "overlap")
    return len(pool)


def all_splits(q, n):
    """Every integer split, including both orientations and all terminal ties."""
    L, R = [0] * n, [0] * n

    def visit(i):
        c = sum(L[j] * R[i-j] for j in range(1, i))
        if i == n:
            yield c, tuple(L), tuple(R)
            return
        for x in range(c + 1):
            L[i], R[i] = x, c - x
            yield from visit(i + 1)

    for L[1] in range(1, q):
        R[1] = q - L[1]
        yield from visit(2)


def coefficient_checks(q, n, c, L, R):
    """Exact truncated-polynomial checks on small splits, including nonmaxima."""
    if L[1] < R[1] or (q == 2 and n >= 3 and not L[2]):
        L, R = R, L
    A = [F(v, q**i) for i, v in enumerate(L)]
    B = [F(v, q**i) for i, v in enumerate(R)]
    X = [1 - sum(A[:i+1]) for i in range(n)]
    Y = [1 - sum(B[:i+1]) for i in range(n)]
    for h in range(n):
        check(sum(X[i] * Y[h-i] for i in range(h+1)) == 1, "renewal identity")
        check(all(Y[i] * Y[h-i] <= Y[h] for i in range(h+1)), "supermultiplicativity")
    weights = [[1] + [1 - B[1]] * (n-1)]
    if R[1] == 1:
        a = A[1]
        sigma = 3 * a * a / 4
        for t in range(1, n):
            if Y[t] >= sigma:
                weights.append([1] + [a - sigma * (a - Y[min(t, h)]) / 4
                                      for h in range(1, n)])
    for W in weights:
        for h in range(1, n):
            for V in (A, B):
                check(sum(V[i] * W[h-i] for i in range(1, h+1)) <= W[h],
                      "weight positivity")
    for d in range(1, n):
        P = [F(0)] * (2 * n)
        for i in range(1, d+1):
            for j in range(d+1-i, d+1):
                P[i+j] += A[i] * B[j]
        check(sum(P) == X[d] * Y[d] <= F(d**d, (d+1)**(d+1)), "truncation")
        for W in weights:
            check(sum(W[h] * P[n-h] for h in range(n-d)) >= F(c, q**n),
                  "weighted comparison")


def exhaustive():
    # Golden values are checked by enumeration, never used for pruning.
    reference = {2: [1, 1, 1, 2, 3, 5, 8, 14, 24],
                 3: [2, 4, 8, 17, 41, 99], 4: [4, 9, 27, 81, 251]}
    count, checked, built = 0, 0, 0
    print("Unrestricted exhaustive split maxima, starting at n = 2")
    for q, expected in reference.items():
        maxima = []
        for n, target in enumerate(expected, 2):
            best = 0
            for c, L, R in all_splits(q, n):
                count += 1
                if n <= {2: 8, 3: 5, 4: 4}[q]:
                    coefficient_checks(q, n, c, L, R)
                    checked += 1
                if c > best:
                    best, witness = c, L[1:]
            check(best == target, "exhaustive maximum")
            check(words(q, n, witness) == size(q, n, witness) == best, "witness")
            built += 1
            maxima.append(best)
        print("q =", q, "   ", *maxima)
    print(count, "splits,", checked, "coefficient checks,", built, "explicit witnesses")


def binary_examples():
    print("\nBinary constructions from the earlier length 35 to 40 note")
    reference = [201599427, 390756098, 757394656, 1470237509, 2863863696, 5578496817]
    print(" n   H   count         S11 residual")
    for n, target in enumerate(reference, 35):
        H = 7 if n <= 37 else 6
        left = (1, 1, 1, 1) + (0,) * (H-5) + (1,)
        c = size(2, n, left)
        check(c == target, "binary construction")
        missing = 2**H - int("".join(map(str, left)), 2)
        center = 2 * 2**H * (n + H - log(n, 2)) / (n*n)
        print(f"{n:2}  {H:2}  {c:10}     {missing - center: .6f}")
    print("Counts checked here. The earlier note supplies the upper bounds.")


def classical_size(q, n, k):
    """Independent run-avoidance count for 0^k J w J, with 0^k absent in w."""
    length = n - k - 2
    check(length >= 0, "classical length")
    endings = [1] + [0] * (k - 1)
    for _ in range(length):
        endings = [(q - 1) * sum(endings)] + endings[:-1]
    return (q - 1)**2 * sum(endings)


def edge_coefficient(q, k, h):
    """Return q^h [z^h] (1-z)/(1-A_0)^2 as an exact integer.

    After replacing z by qz the nonzero coefficients of A_0 are all q-1.
    The two deques track 1/(1-A_0) and 1/(1-A_0)^2 in these coordinates.
    """
    one = deque([1], maxlen=k)
    two = deque([1], maxlen=k)
    for _ in range(h):
        before = two[-1]
        one.append((q-1) * sum(one))
        two.append(one[-1] + (q-1) * sum(two))
    return two[-1] - q * before


def classical_examples():
    print("\nGilbert-Levenshtein checks at n = floor(q^(k+1)/(q-1)) - 3")
    print("Edge = e N Q_(n-k-1)/a^2, prediction = N - n - 2/(q-1)")
    print(" q   k       n   n GL/q^n     n digits/q^n   GL gap      edge      prediction")
    for q, ks in [(2, (3, 4, 6, 9, 12)), (3, (2, 4, 6, 7)), (5, (2, 3, 5))]:
        for k in ks:
            n = q**(k+1) // (q-1) - 3
            gl = size(q, n, (q-1,) * k)
            check(gl == classical_size(q, n, k), "classical count")
            trial = size(q, n, digit_split(q, n))
            scale = q**n
            h = n - k - 1
            Q = edge_coefficient(q, k, h)
            check(Q > 0, "classical edge sign on sample")
            N = F(q**(k+1), q-1)
            edge = float(F(Q, q**h) * N * F(q*q, (q-1)**2)) * e
            prediction = float(N - n - F(2, q-1))
            print(f"{q:2}  {k:2}  {n:6}   {n*gl/scale:.9f}  {n*trial/scale:.9f}"
                  f"   {n*(gl-trial)/scale:+.3e}   {edge:8.5f}  {prediction:8.5f}")
    print("GL gap is the classical density minus the digit density on each row.")


def transition_examples():
    print("\nComparison with the two competitors in the interval proof")
    print("Rows show e N^2 times the signed normalized advantage of the")
    print("rounded competitor for D approximately sqrt(N) and 3 sqrt(N).")
    print(" q   k    near         far")
    for q, ks in [(2, (6, 8, 10, 11)), (3, (4, 5, 6)), (5, (3, 4, 5))]:
        for k in ks:
            mu = F(q, q-1)
            N = mu * q**k
            values = []
            for scale in (1, 3):
                n = int(N) - scale * isqrt(int(N))
                delta = mu * (N-n) / N**2
                v = int(q**(2*k) * (1 - F(1, q**k) - delta))
                digits = []
                for _ in range(2*k):
                    v, d = divmod(v, q)
                    digits.append(d)
                gap = size(q, n, digits[::-1]) - size(q, n, (q-1,)*k)
                check(gap < 0 if scale == 1 else gap > 0, "rounded competitor")
                values.append(e * float(N**2 * gap / q**n))
            print(f"{q:2}  {k:2}  {values[0]:10.6f}  {values[1]:10.6f}")
    for k in range(3, 12):
        for offset in (0, 1):
            n = 2**(k+1) + k - 2 + offset
            base = size(2, n, (1,)*k)
            for i in (2*k-1, 2*k):
                other = size(2, n, (1,)*k + (0,)*(i-k-1) + (1,))
                check(other < base if offset == 0 else other > base, "binary edge")
    print("Binary single-digit comparisons passed at N+k-2 and N+k-1 for k = 3..11.")


def digit_examples():
    print("\nDigit construction and the two-term estimate")
    print("Residual = n (e n c_n / (a q^n) - 1) - log_q n")
    print("       q      n   m   n c_n/q^n    residual")
    for n in (128, 1024, 8192):
        for q in (2, 3, 7, n+1, n*n+1):
            left = digit_split(q, n)
            density = n * size(q, n, left) / q**n
            residual = n * (density * e * q / (q-1) - 1) - log(n, q)
            print(f"{q:8}  {n:5}  {len(left):2}   {density:.9f}  {residual:+.6f}")
    for q, n in ((2, 8), (2, 16), (3, 9), (4, 8)):
        left = digit_split(q, n)
        check(words(q, n, left) == size(q, n, left), "digit witness")
    print("All finite checks passed.")


if __name__ == "__main__":
    exhaustive()
    binary_examples()
    classical_examples()
    transition_examples()
    digit_examples()
