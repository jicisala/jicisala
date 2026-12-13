"""Exact mixed top-coefficient reconstruction. Python 3.10+, standard library."""
from itertools import product
from math import comb


def transform(values, kind):
    """Unnormalized Walsh, subset sum, or subset Moebius transform."""
    out = values.copy()
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2 * step):
            for i in range(start, start + step):
                j = i + step
                if kind == "walsh":
                    out[i], out[j] = out[i] + out[j], out[i] - out[j]
                elif kind == "subset":
                    out[j] += out[i]
                elif kind == "mobius":
                    out[j] -= out[i]
                else:
                    raise ValueError(kind)
        step *= 2
    return out


class Recovery:
    def __init__(self, n, a, take_d):
        assert 0 <= 2*a <= n
        self.a, self.b = a, n-a
        self.size = 1 << n
        self.w = [s.bit_count() for s in range(self.size)]
        self.boundary = [s for s, k in enumerate(self.w) if k == a]
        self.take_d = set(take_d)
        assert self.take_d <= set(self.boundary)
        self.mod = 3
        while 2*(self.mod//3) <= a:
            self.mod *= 3

    def read(self, f, g):
        c, d = transform(f, "mobius"), transform(g, "mobius")
        if any((k > self.a and c[s]) or (k > self.b and d[s])
               for s, k in enumerate(self.w)):
            return None
        return tuple((d[self.size-1-s] if s in self.take_d else c[s]) % self.mod
                     for s in self.boundary)

    def recover(self, data):
        if len(data) != len(self.boundary):
            raise ValueError("One residue per boundary index is required")
        data = tuple(v % self.mod for v in data)
        coeff = [0]*self.size
        for s, v in zip(self.boundary, data):
            coeff[s] = v % 3
        f = [v % 3 for v in transform(coeff, "walsh")]
        if f[0] != 1 or 0 in f:
            return None
        q = 3
        while q < self.mod:
            q *= 3
            # Lift Walsh coefficients, keeping all levels above a zero.
            # Reducing the previous point values separately can add such levels.
            f = transform(coeff, "walsh")
            h = [pow(-2, k, q)*pow(v, -1, q) % q for v, k in zip(f, self.w)]
            inv = pow(self.size, -1, q)
            hh = [v*inv % q for v in transform(h, "walsh")]
            for s, k in enumerate(self.w):
                if k < self.a:
                    coeff[s] = (coeff[s]+hh[s]) % q
            for s, v in zip(self.boundary, data):
                if s in self.take_d:
                    target = v*pow(-2, -self.b, q)
                    coeff[s] = (coeff[s]+hh[s]-target) % q
                else:
                    coeff[s] = v*pow(-2, -self.a, q) % q
            f = [v % q for v in transform(coeff, "walsh")]
            if f[0] != 1:
                return None
        exact = [0]*self.size
        powers = {2**i % q: 2**i for i in range(self.a+1)}
        for s, k in enumerate(self.w):
            if k <= self.a:
                exact[s] = powers.get(f[s], 0)
                if not 1 <= exact[s] <= 1 << k:
                    return None
        low = transform(exact, "mobius")
        f = transform([v if k <= self.a else 0 for v, k in zip(low, self.w)], "subset")
        if any(v <= 0 or (1 << k) % v for v, k in zip(f, self.w)):
            return None
        g = [(1 << k)//v for v, k in zip(f, self.w)]
        return (f, g) if self.read(f, g) == data else None


def standard(n, mask):
    return ([1 << (s & mask).bit_count() for s in range(1 << n)],
            [1 << (s & ~mask).bit_count() for s in range(1 << n)])


def main():
    r = Recovery(4, 2, [3, 6, 10])
    expected = {r.read(*standard(4, t)): standard(4, t) for t in r.boundary}
    assert len(expected) == comb(4, 2)
    count = 0
    for data in product(range(r.mod), repeat=len(r.boundary)):
        got = r.recover(data)
        assert got == expected.get(data)
        count += got is not None
    print("n=4 a=2, mixed selection, vectors", r.mod**len(r.boundary), "valid", count)

    tested = 0
    for n, a, limit in [(3, 1, 3), (6, 3, 20), (8, 4, 70), (12, 6, 3)]:
        boundary = Recovery(n, a, []).boundary
        for choose_d in [[], boundary, boundary[::2], boundary[1::2]]:
            r = Recovery(n, a, choose_d)
            for t in boundary[:limit]:
                pair = standard(n, t)
                assert r.recover(r.read(*pair)) == pair
                tested += 1
    print("other round trips", tested)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization so assertions are enabled.")
    main()
