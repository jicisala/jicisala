# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Arithmetic for triples71.md. Requires sparse71.py and odd87.py."""
from math import comb
from sparse71 import certificate, witness, check


def valuation18(a):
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
    check(Z[18] == 12)


if __name__ == "__main__":
    for a in (83,85,87):
        m = a-16
        d = m-64
        u = d//2
        check(2*65-(m+3) > 1 and 2+(m+3)//3 < 65)
        for c in range(13):
            check(len(certificate(m,16,2,c)) == 15-c)
        for c in range(13,35):
            v = 34-c
            b1 = c-8
            b2 = comb(c,2)-8*c+34
            b3 = comb(c,3)-8*comb(c,2)+34*c-102
            check(b1 > 0)
            check(15*comb(67,3)*b3 > (4*u+1)*(m+3)*comb(v,3))
            check(15*(65-d)*b2 > (15*b1+max(0,v-2))*u*max(0,v-1))
        if a-18 >= 66:
            valuation18(a)
            for c in range(10):
                check(len(certificate(a-18,18,0,c)) == 17-c)
        print("checked a =", a, "and b =", a+18)
