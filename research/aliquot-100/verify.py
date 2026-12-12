"""Offline verification of 100 pairs of aliquot steps. Python 3.9+, standard library."""
import json
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def number(s):
    check(isinstance(s, str) and s.isascii() and s.isdecimal() and not s.startswith("0"),
          f"bad decimal {s!r}")
    return int(s)


def certificate_checker(nodes):
    visited = set()

    @lru_cache(None)
    def prove(p):
        check(p >= 2, "invalid prime")
        if p < 10_000:
            check(all(p % d for d in range(2, isqrt(p) + 1)), f"composite {p}")
            return
        a, factors = nodes[str(p)]
        check(type(a) is int and 1 < a < p, "invalid witness")
        qs = list(map(number, factors))
        check(all(2 <= q < p for q in qs) and prod(qs) == p - 1,
              f"bad decomposition of {p} minus one")
        check(pow(a, p - 1, p) == 1, f"failed Fermat test for {p}")
        for q in set(qs):
            prove(q)
            check(gcd(pow(a, (p - 1) // q, p) - 1, p) == 1, f"bad order for {p}")
        visited.add(str(p))

    return prove, visited


def aliquot(value, pairs, prove):
    """Rebuild the number and compute sigma(value) - value."""
    seen = set()
    x = total = 1
    for base, e in pairs:
        p = number(base)
        check(type(e) is int and 1 <= e <= value.bit_length(), "invalid exponent")
        check(p not in seen, "duplicate prime power")
        seen.add(p)
        prove(p)
        x *= p ** e
        total *= sum(p ** j for j in range(e + 1))
    check(x == value, f"factorization mismatch for {value}")
    return total - x


def check_math(cases, nodes):
    check(len(cases) == 100, "expected 100 problems")
    for k in ("start", "cofactor", "cofactor_id", "value", "term_id"):
        check(len({number(r[k]) for r in cases}) == 100, f"reused {k}")
    prove, visited = certificate_checker(nodes)
    new = set()
    for r in cases:
        i, prev = r["index"], r["prev"]
        check(type(i) is int and i > 0 and r["path"]["through"] == i, "bad index")
        check(r["cofactor_status"] == "C" and r["term_status"] == "CF", "bad initial status")
        check(r["precheck"]["term"] == "CF" and r["precheck"]["cofactor"] == "C", "bad status")
        check(r["precheck"]["kinds"] == ["expr", "expr"], "bad precheck")
        n = number(r["value"])
        check(aliquot(number(prev["value"]), prev["factors"], prove) == n,
              "predecessor mismatch")
        p, q = map(number, r["split"])
        check(10 ** 29 <= p < q and p * q == number(r["cofactor"]), "bad split")
        new.update((p, q))
        powers = r["known"] + [[s, 1] for s in r["split"]]
        check(aliquot(n, powers, prove) == number(r["next_value"]), "successor mismatch")
    check(len(new) == 200, "expected 200 different primes")
    check(visited == set(nodes), "unused certificate nodes")
    print(f"OK   {len(cases)} complete factorizations, {len(new)} distinct split primes, "
          f"{len(visited)} recursive certificates, {2 * len(cases)} aliquot steps")


def check_receipts(cases, receipts):
    reports = receipts["reports"]
    check(len(reports) == len(cases), "receipt count mismatch")
    ids = set()
    for r, t in zip(cases, reports):
        for k in ("term_id", "cofactor_id", "start", "index", "next_value"):
            check(r[k] == t[k], f"receipt mismatch in {k}")
        check(t["before"] == "C" and t["term_before"] == "CF", "unexpected prior state")
        check(t["after"] == t["term_after"] == "FF", "incomplete factorization")
        check(t["report"]["status"] == "FF" and t["next_confirmed"] is True, "report incomplete")
        check(t["report"]["credited"] == 1 and t["displayed_credit"] == "Shangru Song",
              "missing credit")
        factors = t["public_factors"]
        check(sorted(number(f["base"]) for f in factors) == list(map(number, r["split"])),
              "reported factors do not match")
        check(all(f["exponent"] == 1 and f["status"] in ("P", "PRP") for f in factors),
              "unexpected factor status")
        created = set(t["report"]["created_ids"])
        check(created == {f["fid"] for f in factors} and t["credited_fid"] in created
              and any(f["fid"] == t["credited_fid"] and f["base"] == r["split"][0] for f in factors),
              "factor ID mismatch")
        ids.update(created)
    check(len(ids) == 200, "reused IDs")
    print("OK   100 matching submission records (local consistency only)")


if __name__ == "__main__":
    rows = load("records.json")["cases"]
    check_math(rows, load("pratt.json"))
    if (HERE / "receipts.json").is_file():
        check_receipts(rows, load("receipts.json"))
