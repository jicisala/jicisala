"""One-blue check for exceptional red pairs. Python 3, no third-party packages."""
from functools import lru_cache
from itertools import combinations, product

A = frozenset(range(4))
pairs = [frozenset(e) for e in combinations(A, 2)]
triples = [frozenset(t) for t in combinations(A, 3)]


@lru_cache(None)
def states(k, j):
    # Return (exponent, R) in the whole cube. The complementary
    # exponent is determined by these values.
    ans = []
    for x in range(k + 1):
        r = j if x % 2 == 0 else k - j
        for y in range(9):
            if (y - x - 4 + 2*r) % 6 == 0:
                ans.append((x, (2**x - 2**y)//3))
    return ans


def columns(high):
    # T contains exactly one high edge, in each of the three cases.
    T = next(t for t in triples if sum(e < t for e in high) == 1)
    red = {t: -40 if len(high) == 2 or any(e < t for e in high) else 2
           for t in triples}
    choices = []
    for e in pairs:
        total = (4 - sum(red[t] for t in triples if e < t)
                 - 84*sum(e != g and bool(e & g) for g in high))
        base = -84 if e in high else 0
        choices.append([(x, r-base) for x, r in states(3, 2)
                        if min(0, total) <= r-base <= max(0, total)])

    for row in product(*choices):
        x, diff = (dict(zip(pairs, entries)) for entries in zip(*row))
        values = []
        for t in triples:
            r = red[t] + sum(diff[e] for e in pairs if e < t)
            j = 1 + sum(x[e] % 2 for e in pairs if e < t)
            values.append([h for h, v in states(4, j) if v == r])
        for exponents in product(*values):
            H = dict(zip(triples, exponents))
            f = (16 + sum(2**H[t] - 8 for t in triples)
                 - sum(2**x[e] - 4 for e in pairs))
            r = 5 + sum(diff.values())
            j = sum(H[t] % 2 for t in triples)
            for h, v in states(5, j):
                if v == r and 2**h == f:
                    yield 2**H[T] - 8 - sum(2**x[e] - 4 for e in pairs if e < T)


if __name__ == "__main__":
    for edges in ([(0, 1)], [(0, 1), (2, 3)], [(0, 1), (0, 2)]):
        data = list(columns([frozenset(e) for e in edges]))
        print(edges, len(data), max(data))
        if max(data) > 0:
            raise ValueError("A positive quartic coefficient survived")
