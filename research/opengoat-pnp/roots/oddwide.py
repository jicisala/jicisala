# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Finite arithmetic for oddwide.md. Python 3.10+, standard library only."""
from functools import cache
from math import comb, gcd


def check(ok):
    if not ok:
        raise ArithmeticError("failed arithmetic check")


def replay(n,r,j,t,u,b,h):
    """Independently check a successful witness with exact binomials."""
    d = r-j
    check(1 <= t and 0 <= u and 2*r+t+u <= n and 0 <= b < h)
    def term(l):
        return comb(d+t-l,t)*comb(d+t+u-l,u)
    divisor = 2**(b+1)
    check(term(0) % divisor == 2**b)
    if j:
        for l in range(1,min(d,b*j)+1):
            check((term(l)*2**((l+j-1)//j)) % divisor == 0)


@cache
def v(n, k):
    check(n >= k >= 0)
    return k.bit_count() + (n-k).bit_count() - n.bit_count()


def witness(n, r, j, s, L, step):
    """Binary test of ../binary/binary.md with a step of three or six."""
    d = r-j
    for t in range(1, min(n-2*r, len(L)-1-r)+1):
        h = min(step, L[r+t]-s)
        if h <= 0 or v(d+t,t) >= h:
            continue
        for u in range(n-2*r-t+1):
            b = v(d+t,t) + v(d+t+u,u)
            if b < h and all((l+j-1)//j + v(d+t-l,t)
                             + v(d+t+u-l,u) > b
                             for l in range(1, min(d,b*j)+1)):
                replay(n,r,j,t,u,b,h)
                return t, u, b
    return None


def passes(n, T, stop, target):
    """T[r] contains the allowed residues modulo six, stop is exclusive."""
    L = [min(t) for t in T]
    Z = L.copy()
    Z[0] = n+1
    for _ in range(14):
        for r in range(1, stop):
            s = Z[r]
            if s > r:
                continue
            step = 6 if len(T[r]) == 1 else 3
            check(T[r] == {x for x in range(6) if (x-r) % step == 0})
            check(s % step == r % step)
            if all(witness(n,r,j,s,L,step) is not None for j in range(r+1)):
                Z[r] = n+1 if s == r else s+step
        for r in range(1,len(T)):
            base = min(r,min(Z[:r+1]))
            L[r] = base + min((t-base) % 6 for t in T[r])
            check(L[r] <= r)
        if Z[1] > n and all(Z[r] >= r for r in range(1,target)):
            return
    raise ArithmeticError((n,T[:3],Z[:target]))


def initial():
    for a in range(89,189,2):
        K = min((a-g)//2 for g in (1,7,49) if 3*g-2 <= a)
        q = 35 if a <= 95 else 26
        check(K >= 41 and q+4 <= K)
        T = []
        for r in range(a+1):
            if min(r,a-r) < q or (min(r,a-r) < K and (a-2*r)%3):
                T.append({r % 6})
            else:
                T.append({r % 6, (a-r) % 6})
        passes(a,T,K,16)
    print("50 odd caps from 89 to 187 checked")


def truncated():
    for a0,R,D in ((189,69,18),(217,83,19),(301,125,20),(341,145,22),
                   (391,170,23),(611,280,25),(731,340,26)):
        check(2*R+2+max(g for g in (1,7,49) if g <= R+1) <= a0)
        check(R+1 < 343)
        for A in range(3):
            T = [{r%6} if r < 26 or (A-2*r)%3 else {r%6,(r+3)%6}
                 for r in range(R+1)]
            passes(2*R+1,T,R,D)
        print("threshold",a0,"tested through rank",R,"first rank at least",D)


def prime_powers(p, bound):
    out = [1]
    while out[-1] < bound:
        out.append(p*out[-1])
    return out


def interpolation():
    # (maximum d, lower bound on r) for the unit case.
    for D,r0 in ((17,23),(21,62),(24,145)):
        for d in range(D+1):
            for r in range(r0,7*d+2):
                check(any(comb(r+t-1,t) % 21 for t in range(d+1,r)))
        powers3 = prime_powers(3,2**36+24)
        powers7 = prime_powers(7,2**36+24)
        check(all(abs(u-v) > D for u in powers3 for v in powers7
                  if min(u,v) >= r0))
    for s,t in ((42,54),(54,42)):
        for u in range(0,s):
            if (u*t) % s:
                check((2**s-1)//gcd(2**s-1,2**(u*t)-1) > 2**36)
    print("prime powers and mixed deletion bases checked")


if __name__ == "__main__":
    check(comb(62,9) % 9 == 6 and comb(53,9) % 3)
    for a in range(89,96,2):
        for i in range(26,35):
            g = a-2*i
            if g >= 27 and g % 9 == 0:
                check(g == 27 and i-26 <= 8)
                check(3*(i-26) < i-8)
    for modulus,order in ((63,6),(49,21),(81,54),(63**2,378)):
        check(next(i for i in range(1,modulus)
                   if pow(2,i,modulus) == 1) == order)
    check((390-22)*64 < 378*63)
    check((340-16)*64 < 378*63)
    initial()
    truncated()
    interpolation()
