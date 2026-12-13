"""Dimension-independent checks for quartic pairs. Standard library only."""
from functools import lru_cache


def baseline(i):
    return (2**i-2**(4-i))//3


@lru_cache(None)
def states(k, odd):
    out = []
    for x in range(k+1):
        r = k-odd if x % 2 else odd
        for y in range(9):
            if (y-x-4+2*r) % 6 == 0:
                out.append((x, (2**x-2**y)//3))
    return out


def enumerate_face(two_blue):
    # False: five red bits. True: four red bits with a fixed blue pair.
    n = 4 if two_blue else 5
    m = 1 << n
    rank = [s.bit_count() for s in range(m)]
    subs = [[u for u in range(s) if u & s == u] for s in range(m)]
    pred = [[u for u in subs[s] if rank[u]+1 == rank[s]] for s in range(m)]
    h, rho, f = [0]*m, [0]*m, [0]*m
    blue = 2 if two_blue else 0

    def visit(s):
        if s == m:
            yield tuple(h)
            return
        i = rank[s]
        j = sum(h[t] % 2 for t in pred[s]) + blue*(i % 2)
        r0 = sum(rho[t] for t in subs[s])
        f0 = sum(f[t] for t in subs[s])
        if two_blue:
            r0 += baseline(i)
            f0 += 2**i
        for x, value in states(i+blue, j):
            if not two_blue and i <= 2 and (x != i or value != baseline(i)):
                continue
            rho[s], f[s] = value-r0, 2**x-f0
            if i+blue > 3 and rho[s] or i+blue > 4 and f[s]:
                continue
            h[s] = x
            yield from visit(s+1)

    yield from visit(0)


def check(condition):
    if not condition:
        raise ValueError("Unexpected assignment")


def deviations(i):
    return {(2**x-2**y)//3-baseline(i)
            for x in range(i+4) for y in range(9) if (x+y) % 2 == 0}


if __name__ == "__main__":
    check(not any(enumerate_face(False)))
    print("Five ordinary red coordinates: no extension")
    rows = list(enumerate_face(True))
    check(len(rows) == 4)
    check(all(h[0] == 0 and all(h[i] == 1 for i in (1, 2, 4, 8)) for h in rows))
    print("Two blue coordinates: four extensions, standard through red rank one")
    # A zero displacement in R identifies both powers uniquely at red rank zero.
    shifts = set.intersection(*(deviations(i) for i in range(5)))
    check(shifts == {0})
    print("Three blue coordinates: only displacement zero")
