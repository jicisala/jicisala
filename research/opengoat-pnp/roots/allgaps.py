# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Finite computations for allgaps.md. Use Python 3.10+ with oddwide.py."""
from math import comb
from oddwide import passes, check


TABLE = ((82, 16), (90, 18), (102, 20), (138, 22), (150, 24),
                 (178, 27), (202, 28), (302, 32), (370, 34), (406, 35),
                 (424, 36), (600, 40), (734, 42), (960, 43), (1200, 44))


def valuation_table():
    for n, D in TABLE:
        residues = [{r % 6} for r in range(n//2)]
        passes(n, residues, n//2-1, D)
        print("tested through rank", n//2-1, "target", D)


def cutoffs():
    check(next(i for i in range(1, 379) if pow(2, i, 63**2) == 1) == 378)
    check((2397-1)//4 == 599 and 1200//2-1 == 599)
    for ell in range(1, 129):
        cost = 0
        for j in range(ell):
            cost += (-2**(ell-j-1)) % 6
            check(cost >= 3*(j+1)-1)
    check(16*43*2**43 < 2**377)
    check(16*7*2**7+7 < 4**7)
    check((88-16)*64 < 378*63)
    check(1200+42 < 2**18)
    # The even middle, w <= delta+1. Check the short range directly.
    for n, D in TABLE:
        delta = 15 if n == 82 else D-2
        T = 1
        while T <= delta:
            T *= 3
        low = n//2-delta-1
        for r in range(low, T+1):
            check(any(comb(r+t-1, t) % 9 for t in range(delta+1, r)))
        print("middle", n, "minimum r", low, "power", T)
    check(2*3**6 > 2*599)
    check(3**8 > 81*6+124)


if __name__ == "__main__":
    cutoffs()
    valuation_table()
