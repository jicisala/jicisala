"""Rebuild each sequence term and certify every prime with integer arithmetic."""
import json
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


def lucas14(n):
    values = [14] + [2**j - 1 for j in range(1, 14)]
    for _ in range(14, n + 1):
        values.append(sum(values[-14:]))
    return values[n]


def term(expr):
    return {
        "Y(14,377)": lambda: lucas14(377),
        "21^91+91": lambda: 21**91 + 91,
        "20^90-21": lambda: 20**90 - 21,
    }[expr]()


if __name__ == "__main__":
    cases = records["cases"]
    check([r["expression"] for r in cases] == ["Y(14,377)", "21^91+91", "20^90-21"],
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
