"""Six coordinates essential modulo seven in the modular quartic problem.
Python 3.10 or later, no dependencies. See finite.md.
"""


def check():
    n = 6
    size = 1 << n
    wt = [s.bit_count() for s in range(size)]
    lower = [[i for i in range(s) if (i & s) == i] for s in range(size)]
    pred = [[s ^ (1 << i) for i in range(n) if s & (1 << i)] for s in range(size)]
    f, g, r, h = ([0] * size for _ in range(4))
    visits = [0] * (size + 1)

    def visit(s, active):
        visits[s] += 1
        if s == size:
            if active == size - 1:
                raise ArithmeticError(('All six essential', h))
            return
        m = wt[s]
        gf = sum(g[i] for i in lower[s]) % 7
        ff = sum(f[i] for i in lower[s]) % 63
        rf = sum(r[i] for i in lower[s]) % 63
        odd = sum(h[i] & 1 for i in pred[s])
        for x in range(min(5, m) + 1):
            if m == 1 and x != int(s < (1 << p)):
                continue
            g[s] = ((1 << (m - x)) - gf) % 7
            if m > 2 and g[s]:
                continue
            f[s] = ((1 << x) - ff) % 63
            if m > 4 and f[s]:
                continue
            flips = m - odd if x % 2 else odd
            y = (x + 4 - 2 * flips) % 6
            r[s] = ((1 << x) - (1 << y) - rf) % 63
            if m > 3 and r[s]:
                continue
            h[s] = x
            visit(s + 1, active | (s if f[s] % 7 else 0))

    print("p v1 v2 v4 v8 v16 v32 v64")
    for p in range(1, n + 1, 3):
        visits = [0] * (size + 1)
        visit(0, 0)
        print(p, *(visits[1 << i] for i in range(n + 1)))


if __name__ == "__main__":
    check()
