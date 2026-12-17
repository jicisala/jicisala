"""Arithmetic checks for zeros.md and odd.md. Python 3.10+."""
from pathlib import Path
from math import comb, gcd
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "binary"))
from binary import witness, check


TABLE = ((82, 16), (90, 18), (102, 20), (122, 22), (138, 24),
         (150, 26), (178, 28), (202, 30), (302, 32), (370, 34), (406, 35))


def even(a, d):
    # A certificate at this threshold also works on a larger red ground set.
    L = [r % 6 for r in range(a + 1)]
    Z = L.copy()
    Z[0] = a + 1
    while True:
        changed = False
        for k in range(1, a // 2):
            s = Z[k]
            if s <= k and all(witness(a, k, j, s, L) is not None
                              for j in range(k + 1)):
                Z[k] = s + 6 if s < k else a + 1
                changed = True
        for r in range(1, a + 1):
            c = min(r, min(Z[:r+1]))
            new = c + (r-c) % 6
            if new > L[r]:
                L[r] = new
                changed = True
        if not changed:
            break
    check(Z[1] == a+1 and all(Z[k] >= k for k in range(1, d)))
    print("threshold", a, "first possible negative rank at least", d)


def odd():
    cases = []
    for a in range(25, 48, 2):
        for i in range(a // 2 + 1):
            g = a-2*i
            if g % 3:
                if g <= 7:
                    check(63 > a-i+1 and i > 0)
                continue
            if g > 9:
                if g % 9 == 0 and i >= 8:
                    cases.append((a, i, g))
            else:
                m = a-i
                check(8 <= i <= 22 and m <= 28 and 8*m <= 32*7)
                check(g != 3 or 2*i > m)
    check(cases == [(43, 8, 27), (45, 9, 27), (47, 10, 27)])
    print("before local hypergraph test", cases)
    # On 11 or 12 vertices every graph degree is 10.
    check((11*10*9//6) % 9 != 0)
    check(12-2-2 < 9)
    # On 13 vertices the missing edges are disjoint cycles among lows.
    # Distinct cycles violate the equal missing-neighbor rule. Test one cycle.
    possible = [0]
    for q in range(3, 14):
        omitted = [{(v-1) % q, (v+1) % q} for v in range(q)]
        if any(omitted[u] != omitted[v] for v in range(q)
               for u in range(v) if u not in omitted[v]):
            continue
        triples = (13*12-2*q)*9//6
        if triples % 9 == 0:
            possible.append(q)
    check(possible == [0, 3])
    print("possible numbers of degree-ten vertices on 13 points", possible)


if __name__ == "__main__":
    for mod, order in ((63, 6), (49, 21), (63**2, 378)):
        check(next(k for k in range(1, mod) if pow(2, k, mod) == 1) == order)
    check(gcd(2**17-2**8, 63) == 7 and comb(20, 3) % 9 == 6)
    check((2**16-2**9) % 7 != 0 and (2**14-2**11) % 7 == 0)
    orders = [j for j in range(10) if comb(11-j, 2) % 7 == 0]
    check(orders == [3, 4] and [j for j in orders if (17-j) % 7 == 0] == [3])
    check([comb(16-l, 7) % 7 for l in range(4)] == [2, 2, 2, 1])
    for r, d in ((9, 6), (16, 3), (2, 2)):
        check(d < 7 and d <= r <= 25-d)
    print("cap 25 transfer arithmetic verified")
    odd()
    for a, d in TABLE:
        even(a, d)
    for a in range(82, 407, 4):
        d = max(d for t, d in TABLE if t <= a)
        check(a-d <= 372 and (a-d)*64 < 378*63 and a-64 < 378)
    print("verified 12 odd caps and 82 even caps")
