"""Exclude the two supports from quintic.cpp. Python 3.10 or later."""
from itertools import combinations, combinations_with_replacement, product

U = (1, 2, 4)


def check(test):
    if not test:
        raise AssertionError("failed lifting check")


def subsets(n, d):
    return sorted(sum(1 << j for j in I) for I in combinations(range(n), d))


def support(n):
    return [v for v in subsets(n, 3) if (v & 1 if n == 5 else v not in (7, 56))]


def inside(y, parts):
    return [i for i, x in enumerate(parts) if x & y == x]


def weight_rows(n):
    triples = support(n)
    tests = [[] for _ in triples]
    for y in range(1 << n):
        row = inside(y, triples)
        if row:
            check(len(row) % 3 != 2)
            tests[row[-1]].append((row, len(row) % 3))
    w = []

    def generate():
        j = len(w)
        if j == len(triples):
            yield tuple(w)
            return
        for x in U:
            w.append(x)
            if all(sum(w[t] for t in row) % 7 in (U if v else (0,)) for row, v in tests[j]):
                yield from generate()
            w.pop()
    return list(generate())


def feasible(n, L):
    pairs = subsets(n, 2)
    H = support(n)
    D = dict(zip(H, L, strict=True))
    high = [(inside(y, pairs), inside(y, H)) for y in range(1 << n) if y.bit_count() >= 4]
    test = [(sum(1 << i for i in inside(t, pairs)), D.get(t, 0)) for t in subsets(n, 3)]
    # Each bit of q marks a pair with value four.
    for q in range(1 << len(pairs)):
        if any((3*(z & q).bit_count()+j) % 7 not in (0, 3) for z, j in test):
            continue
        if all((1+3*sum(q >> i & 1 for i in r)+sum(L[i] for i in t)) % 7 in U
               for r, t in high):
            return True
    return False


def triangles(n):
    weights = weight_rows(n)
    forms = {tuple(-sum(t) % 7 for t in zip(*c))
             for c in combinations_with_replacement(weights, 3)}
    candidates = [l for l in forms if set(l) <= {0, 1, 3, 4, 5}]
    good = [l for l in candidates if feasible(n, l)]
    print(n, len(weights), len(forms), len(candidates), len(good))
    check(good == [(0,)*len(support(n))])
    return weights


def check_B(weights):
    for w in weights:
        f = dict(zip(support(6), w, strict=True))
        a = [[f[(7 ^ (1 << i)) | (8 << j)] for j in range(3)] for i in range(3)]
        b = [[f[(1 << i) | (56 ^ (8 << j))] for j in range(3)] for i in range(3)]
        for mat in (a, b):
            check(all(sorted(r) == list(U) for r in mat))
            check(all(sorted(r) == list(U) for r in zip(*mat)))
        check(a != b)


def value(z, single, pairs, Y):
    k = len(Y)
    edges = combinations(range(4), 2)
    return ((k-1)*(k-2)//2*z + (2-k)*sum(single[i] for i in Y)
            + sum(w for w, e in zip(pairs, edges, strict=True) if set(e) <= set(Y))) % 7


def check_A(weights):
    # With the center present the six specified pair values are twice the labels.
    edge_list = list(combinations(range(4), 2))
    sets = [s for k in range(5) for s in combinations(range(4), k)]
    for w in weights:
        coeff = dict(zip(support(5), w, strict=True))
        pairs = tuple(2*coeff[1 | (2 << i) | (2 << j)] % 7 for i, j in edge_list)
        check(pairs[3:] == pairs[:3][::-1] and sorted(pairs[:3]) == list(U))
        count = 0
        for z in (1, 4):
            for s in product(U, repeat=4):
                on = [value(z, s, pairs, Y) for Y in sets]
                if any(x not in U for x in on):
                    continue
                for t in (1, 4):
                    for b in product((1, 4), repeat=4):
                        p = [(v+z-t-s[i]-s[j]+b[i]+b[j]) % 7
                             for v, (i, j) in zip(pairs, edge_list, strict=True)]
                        off = [value(t, b, p, Y) for Y in sets]
                        if any(x not in U for x in off):
                            continue
                        count += 1
                        check(off == on and z == 4 and s == (1, 1, 1, 1))
                        for j, l in product(range(7), repeat=2):
                            if all((x+j+l*len(Y)) % 7 in U and (y+l*(len(Y)-2)) % 7 in U
                                   for x, y, Y in zip(off, on, sets)):
                                check(j == l == 0)
                        # Coefficient on all five blue variables in G at this red pair.
                        total = 0
                        for i, row in enumerate((off, on)):
                            for v, Y in zip(row, sets):
                                f = 2*v if i and len(Y) == 2 else v
                                total += (-1)**(5-i-len(Y))*2**(2+i+len(Y))*f*f
                        check(total % 7 == 4)
        check(count == 1)


if __name__ == "__main__":
    check_A(triangles(5))
    check_B(triangles(6))
    print("Both supports excluded.")
