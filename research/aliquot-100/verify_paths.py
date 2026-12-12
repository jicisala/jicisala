"""Optional offline check of the full paths, starting with a(0). Needs python-flint."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import prod

from flint import fmpz
from verify import HERE, aliquot, check, check_math, load, number


@lru_cache(None)
def prove(p):
    check(fmpz(p).is_prime() == 1, f"composite {p}")


def walk(r, lines):
    n = number(r["start"])
    check(next(lines).strip() == f"@{n}", "unexpected start")
    h = sha256()
    for i in range(r["index"]):
        h.update(f"{n}\n".encode("ascii"))
        if i + 1 == r["index"]:
            check(n == number(r["prev"]["value"]), "wrong predecessor")
        # Each line leaves out one occurrence of the largest prime.
        parts = list(map(number, next(lines).split()))
        last, remainder = divmod(n, prod(parts))
        check(remainder == 0 and last >= max(parts, default=2), "bad path factors")
        parts.append(last)
        n = aliquot(n, [(str(p), e) for p, e in Counter(parts).items()], prove)
    h.update(f"{n}\n".encode("ascii"))
    check(n == number(r["value"]), "path ends at a different term")
    check(h.hexdigest() == r["path"]["sha256"], "path digest mismatch")
    return r["index"]


if __name__ == "__main__":
    rows = load("records.json")["cases"]
    check_math(rows, load("pratt.json"))
    with (HERE / "paths.txt").open(encoding="ascii") as f:
        total = sum(walk(r, f) for r in rows)
        check(next(f, None) is None, "unexpected extra steps")
    print(f"OK   {len(rows)} paths from step zero, {total} steps to the old endpoints, "
          f"{prove.cache_info().misses} distinct path primes checked by FLINT")
