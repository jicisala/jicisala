"""Finite arithmetic in odd77.md, standard library only, Python 3.10+."""
from itertools import combinations_with_replacement
from math import comb, gcd


def check(condition):
    if not condition:
        raise ArithmeticError("failed check")


def survives(d, tests, prime):
    return all(comb(d+t, t) % prime == 0 for t in tests)


def audit(a):
    check(64*a < 63*(a+2))
    mod_seven = []
    surviving = []
    for i in range(a//2 + 1):
        g = a-2*i
        c = 2**(a-i)-2**i
        check(c % 3 != 0)
        if g % 3:
            check(gcd(c, 63) == 1)
            tests = [s for s in range(1, g+1) if (g-2*s) % 3 == 0]
            if all(comb(g, s) % 7 == 0 for s in tests):
                check(g in (1, 7, 49))
                if g == 49:
                    check(i <= 14 and 14 in tests)
                    check(not any(survives(d, [14], 7) for d in range(i+1)))
                else:
                    mod_seven.append(g)
                    check(i > 0 and a-i+1 <= 43)
            continue
        check((c-7*2**i) % 63 == 0)
        if g > 9:
            check(g-2 > 7 and (g-2) % 3 != 0)
            if g % 9 or i < 8:
                continue
            check(27 <= g <= 61 and i <= 25)
            check(all(g-2*t > 7 and (g-2*t) % 3 for t in (1, 2, 4)))
            check(gcd(g-3, 9) == gcd(g-6, 9) == gcd(comb(9, 3), 9) == 3)
            check(not any(survives(d, (1, 3, 9), 3) for d in range(i+1)))
            continue
        m = a-i
        check(g in (3, 9) and 20 <= i <= 37 and m <= 43)
        check((8*m)//7 <= 49 and (8*m)//7-m <= 6)
        check(a+i >= a+(a-9)//2)
        surviving.append(g)
    check(mod_seven == [7, 1] and surviving == [9, 3])

    for k in range(1, a-63):
        check(k <= 13 and 64*(a-k) < 378*63)
        if k >= 6:
            check(a >= 70 and (a-9)//2 >= 31)
            check(all(29-r <= a-2*r for r in range(1, 29)))
    return a+(a-9)//2-1


def witness(r, j, s, L):
    d = r-j
    R = len(L)-1
    for t in range(1, R-r+1):
        h = min(2, L[r+t]-s)
        if h <= 0:
            continue
        for u in range(R-r-t+1):
            def w(l):
                return comb(d+t-l, t) * comb(d+t+u-l, u)
            if w(0) % 2:
                return t, u
            if h == 2 and w(0) % 4 == 2 and all(
                    w(l) % 2 == 0 for l in range(1, min(j,d)+1)):
                return t, u
    return None


def binary():
    R = 29
    inf = R+1
    L = [r % 6 for r in range(R+1)]
    Z = L.copy()
    Z[0] = inf
    expected = ([inf]*3 + [4,5,6,7,8,9,4,5,6,7],
                [inf]*7 + [8,9,10,11,12,13])
    for target in expected:
        for r in range(1, R):
            s = Z[r]
            if s <= r and all(witness(r,j,s,L) is not None for j in range(r+1)):
                Z[r] = inf if s == r else s+6
        for r in range(1, R+1):
            c = min(r, min(Z[:r+1]))
            L[r] = c + (r-c) % 6
        check(Z[1:14] == target)
    print("Two passes on ranks 0 to 29 give nonnegative coefficients through 13.")


if __name__ == "__main__":
    binary()
    check(len({(2**u+2**v) % 63 for u, v in
               combinations_with_replacement(range(6), 2)}) == 21)
    for modulus, order in ((63, 6), (49, 21), (63**2, 378)):
        check(next(i for i in range(1, modulus) if pow(2, i, modulus) == 1)
              == order)
    check(8*(512-43) > 7*512)
    check(max(comb(s, t) for s in range(50) for t in range(7)) == comb(49, 6))
    check(2**39 + 63*comb(49, 6) < 2**42)
    upper = {a: audit(a) for a in range(49, 78, 2)}
    check(upper[49] == 68 and upper[77] == 110)
    print("First gap 3 or 9 for these 15 odd caps. Last b excluded:", upper)
