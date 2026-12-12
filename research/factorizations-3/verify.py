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


if __name__ == "__main__":
    cases = records["cases"]
    check([r["expression"] for r in cases] == ["2^427+35"],
          "incorrect case list")
    for row in cases:
        expr = row["expression"]
        split = list(map(int, row["split"]))
        known = list(map(int, row["known_factors_with_multiplicity"]))
        check(len(split) >= 2 and prod(split) == int(row["cofactor"]), expr)
        check(2**427 + 35 == int(row["value"]) == prod(known + split), expr)
        for p in known + split:
            prime(p)
        print("OK", expr, "=", " * ".join(map(str, known + split)))
    print("Verified the complete factorization.")
