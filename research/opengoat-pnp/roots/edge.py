"""Finite parameter checks and sample determinant checks for edge.md."""
from math import comb


def check(test):
    if not test:
        raise ArithmeticError("failed check")


def v3(n):
    check(n > 0)
    ans = 0
    while n % 3 == 0:
        ans += 1
        n //= 3
    return ans


def low_ranks():
    steps = (1, 2, 7, 14, 49, 50, 56)
    for d in range(43):
        for residue in (1,2):
            check(any(t % 3 == residue and comb(d+t,t) % 7 for t in steps))
    check(42+max(steps) <= 100 and 84+max(steps) <= 140)
    check(43-(27-1)//2 > 29 and 3*27-1 > 29)
    check(next(k for k in range(1,63**2) if pow(2,k,63**2) == 1) == 378)
    print("Verified 86 no-carry witnesses and the two rank cutoffs.")


def determinant_samples():
    count = 0
    for j in range(1,21):
        loss_bound = 0
        while 3**(loss_bound+2) <= 9+4*j:
            loss_bound += 1
        check(loss_bound <= max(1,j-1))
        for r in range(4*j+2,601):
            # c_(j-1) - w - 1 equals r-4j+2.
            n = r-4*j+2
            t = 1
            while 3*t < n:
                t *= 3
            check(3 <= t < n and 3*t >= n)
            low = comb(r+t-2,t-1)
            mid = comb(r+t-1,t)
            high = comb(r+t,t+1)
            det = mid*mid-low*high
            check(t*(t+1)*det == mid*low*(r-1))
            loss = v3(det)-min(v3(mid),v3(low))
            check(loss == v3(mid)+max(0,v3(r-1)-v3(t)))
            check(v3(mid) == v3((r-1)//t+1))
            check(loss <= loss_bound)
            count += 1
    print("Verified",count,"sample determinant and valuation identities.")


def deletion_samples():
    for m in range(1,120):
        for r in range(1,80):
            check(comb(m+r,2)+comb(r+1,2) == r*(m+r)+comb(m,2))
            for unused in (r,r+1):
                check(comb(unused,2)+comb(r+1,2) == r*unused)
    print("Verified the two deletion identities on sample sizes.")


if __name__ == "__main__":
    low_ranks()
    determinant_samples()
    deletion_samples()
    a = 256
    checked = a+sum(comb(a,i)*comb(a,i+1) for i in range(101))
    total = comb(2*a,a-1)
    check(10**6*checked < total)
    check(2**(2*3**4) == (2**81)**2)
    print("Fraction at size 255 for a=256:",checked / total)
