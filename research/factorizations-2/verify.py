"""Rebuild each sequence term and certify every prime with integer arithmetic."""
import json
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
records = json.loads((HERE / "records.json").read_text(encoding="utf-8"))
certs = json.loads((HERE / "pratt.json").read_text(encoding="utf-8"))


def check(ok, message):
    if not ok:
        raise ValueError(message)


@lru_cache(None)
def prime(p):
    """Lucas primality test, with a complete recursive factorization of p-1."""
    check(p >= 2, f"invalid candidate {p}")
    if p < 10_000:
        check(all(p % k for k in range(2, isqrt(p) + 1)), f"composite {p}")
        return
    a, factors = certs[str(p)]
    factors = list(map(int, factors))
    check(all(2 <= q < p for q in factors) and prod(factors) == p - 1,
          f"incorrect factorization of {p}-1")
    check(1 < a < p and pow(a, p - 1, p) == 1, f"invalid witness for {p}")
    for q in set(factors):
        prime(q)
        check(gcd(pow(a, (p - 1) // q, p) - 1, p) == 1,
              f"witness {a} fails for p={p}, q={q}")


def distinct(n):
    # Euler's pentagonal theorem. With E(x) = product(1 - x^k),
    # the generating function for distinct parts is E(x^2) / E(x).
    terms = {}
    k = 1
    while k * (3*k - 1) // 2 <= n:
        for j in (k * (3*k - 1) // 2, k * (3*k + 1) // 2):
            terms[j] = (-1)**k
        k += 1
    values = [1]
    for i in range(1, n+1):
        total = terms.get(i//2, 0) if i % 2 == 0 else 0
        for j, sign in terms.items():
            if j > i:
                break
            total -= sign * values[i-j]
        values.append(total)
    return values[n]


def term(expr):
    return {
        "G(13,12)": lambda: sum(Fraction(1, p**13) for p in
                              (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)).numerator,
        "D(21571)": lambda: distinct(21571),
    }[expr]()


if __name__ == "__main__":
    cases = records["cases"]
    check([r["expression"] for r in cases] == ["G(13,12)", "D(21571)"],
          "incorrect case list")
    for row in cases:
        expr = row["expression"]
        split = list(map(int, row["split"]))
        known = list(map(int, row["known_factors_with_multiplicity"]))
        check(len(split) >= 2 and prod(split) == int(row["cofactor"]), expr)
        check(term(expr) == int(row["value"]) == prod(known + split), expr)
        for p in known + split:
            prime(p)
        print("OK", expr, "=", " * ".join(map(str, known + split)))
    print(f"Verified {len(cases)} complete factorizations.")
