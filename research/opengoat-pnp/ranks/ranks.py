"""Elementary checks for ranks.md. Runs under Python 3.10+."""
from math import comb


def vp(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def identities():
    # Use a unit array supported at I. Permutations allow I = range(k).
    count = 0
    for a in range(2, 23, 2):
        for k in range(a//2):
            g = a - 2*k
            for d in range(k+1):
                for s in range(g+1):
                    expected = 0 if d > s else comb(a-k-d, s-d)
                    actual = sum(comb(g,s-q)*comb(k-d,q-d)
                                 for q in range(d,s+1))
                    assert expected == actual
                    count += 1
                # For a k-set at distance d from I, w_l counts the
                # l-subsets avoiding I. This checks (2), including signs.
                for q in range(k+1):
                    expected = comb(k-d,k-q)
                    actual = sum((-1)**l*comb(k-l,q)*comb(d,l)
                                 for l in range(k-q+1))
                    assert expected == actual
                    count += 1
    return count


def arithmetic(limit):
    passes = 0
    for g in range(6, limit+1, 6):
        j = 7**vp(g,7)
        assert j % 3 and (g-2*j) % 3 and comb(g,j) % 7
        t = 3**vp(g,3)
        s = t//3
        assert g-2*s > 0 and (g-2*s) % t
        assert vp(comb(g,s),3) == 1
        for d in range(t, (limit-g)//2+1, t):
            if (g+2*d) % (3*t):
                continue
            assert vp(comb(d,s),3) == vp(comb(g+d,s),3) == 1
            assert all(comb(d,q)%3 == 0 for q in range(1,s+1))
            passes += 1
    residues = {(2**u-1)%63 for u in range(6)}
    assert {x for x in residues if x%7 == 0} == {0,7}
    assert all((x+y)%63 for x in residues for y in residues if x or y)
    return passes


if __name__ == "__main__":
    print("Incidence identity checks", identities())
    print("Gap and offset pairs through 2048", arithmetic(2048))
    print("Additional exact caps", list(range(34,63,4)))
