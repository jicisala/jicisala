# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Exact checks for sparse71.md. Keep beside odd87.py."""
from fractions import Fraction
from itertools import combinations
from math import comb, prod
from odd87 import witness


def check(test):
    if not test:
        raise ArithmeticError("failed check")


def valuation(a):
    q = (a-9)//2
    T = [{r % 6} if r < q or r > a-q else {r % 6, (a-r) % 6}
         for r in range(a+1)]
    L = [min(t) for t in T]
    Z = L.copy()
    Z[0] = a+1
    for _ in range(3):
        for r in range(1,q):
            s = Z[r]
            if s <= r and all(witness(a,r,j,s,L) is not None
                              for j in range(r+1)):
                Z[r] = a+1 if s == r else s+6
        for r in range(1,a+1):
            c = min(r,min(Z[:r+1]))
            L[r] = c+min((t-c) % 6 for t in T[r])
            check(L[r] <= r)
    check(Z[16:18] == [10,11])


def components(k):
    D = 2*k+1
    y = k-4
    f = (Fraction(y*(y-1),2) - Fraction(k*(65*y+D),132)
         + Fraction(k*(k+1),8) - Fraction(3*comb(D,2),comb(66,2)))
    check(f > 0 and y-Fraction(1,2)-Fraction(65*k,132) > 0)
    print("k",k,"component inequality at",y,"at least",f)


def certificate(m,k,e,c):
    d = m-64
    h = m+2*k+e-c
    for roots in combinations(range(1,k+e+1),k-c-1):
        left = prod(roots)*comb(h-d,64)
        right = sum(max(0,-(-2)**t*prod(r-t for r in roots))*comb(h,m+t)
                    for t in range(1,k+e+1) if t not in roots)
        if left > right:
            return roots
    raise ArithmeticError((m,k,e,c))


if __name__ == "__main__":
    for k in (16,17):
        components(k)
    count = 0
    for a in (83,85,87):
        valuation(a)
        for k in (16,17):
            m = a-k
            check(66 <= m <= 71 and 64*m//63 == m+1)
            for e in (0,1):
                for c in range(k-4):
                    roots = certificate(m,k,e,c)
                    check(len(roots) == k-c-1)
                    count += 1
    check(count == 150)
    print("Checked 150 strict polynomial inequalities and all rank bounds.")
