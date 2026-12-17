"""Arithmetic for odd87.md, using the test in ../binary/binary.md."""
from functools import cache
from math import comb, gcd


def check(ok):
    if not ok:
        raise ArithmeticError("failed check")


@cache
def v(n, k):
    x = comb(n, k)
    check(x > 0)
    return (x & -x).bit_length()-1


def witness(a, r, j, s, L):
    # Equation (1) of section 2 in binary.md.
    d = r-j
    for t in range(1, a-2*r+1):
        h = min(6, L[r+t]-s)
        if h <= v(d+t,t):
            continue
        for u in range(a-2*r-t+1):
            b = v(d+t,t) + v(d+t+u,u)
            if b < h and all((l+j-1)//j + v(d+t-l,t) +
                             v(d+t+u-l,u) > b
                             for l in range(1, min(d,b*j)+1)):
                return t, u, b
    return None


def binary(a):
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
    check(all(Z[r] >= r for r in range(1,16)))
    print("cap",a,"Z[1:16] after three passes",Z[1:16])


def gaps(a):
    check(64*a < 63*(a+2))
    for i in range(a//2+1):
        g = a-2*i
        c = 2**(a-i)-2**i
        check(c % 3 != 0)
        if g % 3:
            check(gcd(c,63) == 1)
            upper = [s for s in range(1,g+1) if (g-2*s) % 3 == 0]
            if all(comb(g,s) % 7 == 0 for s in upper):
                check(g in (1,7,49))
                if g == 49:
                    check(i <= 19 and 14 in upper)
                    check(all(comb(d+14,14) % 7 for d in range(i+1)))
                else:
                    check(i > 0 and a-i+1 <= 48)
            continue
        check((c-7*2**i) % 63 == 0)
        if g <= 9:
            m = a-i
            check(g in (3,9) and i <= 42 and m <= 48)
            check(i != 42 or (a,g) == (87,3))
            check((8*m)//7 <= 54 and (8*m)//7-m <= 6)
            continue
        check(g-2 > 7 and (g-2) % 3)
        if g % 9 or i < 8:
            continue
        check(g >= 27 and i <= 30)
        check(all(g-2*t > 7 and (g-2*t) % 3 for t in (1,2,4)))
        check(gcd(g-3,9) == gcd(g-6,9) == 3)
        for d in range(i+1):
            if all(comb(d+t,t) % 3 == 0 for t in (1,3,9)):
                j = i-d
                check(g == 27 and d == 26 and j <= 4 and a-2*j == 79)
    for k in range(1,a-63):
        check(k < 378 and 64*(a-k) < 378*63)


def height():
    D = set(range(43))
    for t in (1,2,4,8,16,32):
        r = 42+t
        check(r % 6 > 0 and (t > 2 or (87-r) % 6 > 0))
        check(t <= 2 or 87-r < 42)
        check(all(t <= d+3 for d in D))
        D = {d for d in D if comb(d+t,t) % 2 == 0}
    check(not D)
    check(8*(512-48) > 7*512 and 54 < 84)
    check(2**39 + 63*comb(54,6) < 2**42)


if __name__ == "__main__":
    check([comb(62-h,9-h) % 9 for h in range(9)] == [6]+[0]*8)
    check(64*64//63 == 65 and (4096-64)*64 > 2*4096)
    check(79+(79-9)//2-1 == 113)
    height()
    for a in range(79,88,2):
        gaps(a)
        binary(a)
    print("Checked the ninth lower sum, five odd caps and the height bounds.")
