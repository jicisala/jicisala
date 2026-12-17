"""Prove the red-rank valuation bounds in binary.md (Python 3.10+)."""
from math import comb
from functools import cache


def check(ok):
    if not ok:
        raise ArithmeticError("failed valuation check")


@cache
def v(n, k):
    x = comb(n, k)
    check(x > 0)
    return (x & -x).bit_length() - 1


def witness(a, k, j, s, L):
    """Try to rule out largest nonzero pair difference order j."""
    d = k-j
    for t in range(1, a-2*k+1):
        h = min(6, L[k+t]-s)
        if h <= 0 or v(d+t,t) >= h:
            continue
        for u in range(a-2*k-t+1):
            b = v(d+t,t) + v(d+t+u,u)
            if b >= h:
                continue
            # For l > b*j, the coefficient alone is divisible by 2^(b+1).
            if all((l+j-1)//j + v(d+t-l,t) + v(d+t+u-l,u) > b
                   for l in range(1, min(d,b*j)+1)):
                return t, u, b
    return None


def prove(a):
    mid = a//2 if a % 4 == 0 else -1
    L = [r % 6 if r != mid else 0 for r in range(a+1)]
    infinity = a+1
    Z = L.copy()
    Z[0] = infinity
    passes = 0
    while True:
        changed = False
        for k in range(1,a//2):
            s = Z[k]
            if s > k:
                continue
            if all(witness(a,k,j,s,L) is not None for j in range(k+1)):
                Z[k] = s+6 if s < k else infinity
                passes += 1
                changed = True
        for r in range(1,a+1):
            if r == mid:
                continue
            c = min(r, min(Z[:r+1]))
            new = c + (r-c) % 6
            if new > L[r]:
                L[r] = new
                changed = True
        if not changed:
            break
    check(Z[1:12] == [infinity]*11)
    check(Z[12:17] == [12,13,14,15,10])
    check(L[1:16] == list(range(1,16)))
    print("cap",a,"successful increases of Z",passes,"Z[12..16]",Z[12:17])


def paths():
    # The first upper row for m=36,38,40. Use the common bound.
    check(sum(comb(3200,j)*3**j for j in range(41)) < 64**62)
    arrows = [(s,t) for s in range(-6,7) for t in range(-6,62)
              if (s+2*t)%63 == 0 and (s or t)]
    check(len(arrows)<64 and 41<64)
    check(len({t for s,t in arrows}) == len(arrows))
    for s,t in arrows:
        check(abs(t) > 6 or abs(t) < abs(s))
    print("arrows",arrows)


if __name__ == "__main__":
    for a in (72,74,76,78,80):
        prove(a)
    paths()
