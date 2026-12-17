"""Rank-five sign patterns under triple parity. See oddmarks.md.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations

V = range(5)
EDGES = list(combinations(V, 2))
PERMS = list(permutations(V))
EDGE_MAP = {
    p: [EDGES.index(tuple(sorted((p[i], p[j])))) for i, j in EDGES]
    for p in PERMS
}


def check(ok):
    if not ok:
        raise ArithmeticError("unexpected sign pattern")


def degrees():
    graphs = defaultdict(list)
    for g in range(1024):
        degree = tuple(sum((g >> j) & 1 for j, e in enumerate(EDGES)
                           if i in e) % 3 for i in V)
        graphs[degree].append(g)
    return graphs


GRAPHS = degrees()


def reindex(x, p):
    return sum(((x >> a) & 1) << i for i, a in enumerate(p))


def transpose(rows):
    return tuple(sum(((v >> i) & 1) << j for j, v in enumerate(rows))
                 for i in range(len(rows)))


def representatives(z):
    choices = [i for i in range(32) if i.bit_count() % 3 == z]
    for n in combinations_with_replacement(choices, 5):
        if any(r.bit_count() % 3 != z for r in transpose(n)):
            continue
        if all(tuple(sorted(reindex(r, p) for r in n)) >= n for p in PERMS):
            yield n


def options(n):
    # For a blue pair, possible graphs of red pairs.
    return [GRAPHS[tuple(((v >> i & 1)+(v >> j & 1)) % 3 for v in n)]
            for i, j in EDGES]


def complete(n):
    cols = options(n)

    def extend(i, prefix, rows):
        if i == 10:
            yield prefix
            return
        for g in cols[i]:
            refined = [[v for v in row if (v >> i & 1) == (g >> j & 1)]
                       for j, row in enumerate(rows)]
            if all(refined):
                yield from extend(i+1, prefix+(g,), refined)

    yield from extend(0, (), options(transpose(n)))


def symmetries(n):
    for exchange in (False, True):
        m = transpose(n) if exchange else n
        for p in PERMS:
            if any(n[i].bit_count() != m[p[i]].bit_count() for i in V):
                continue
            for q in PERMS:
                if all(n[i] == reindex(m[p[i]], q) for i in V):
                    yield EDGE_MAP[p], EDGE_MAP[q], exchange


def image(d, p, q, exchange):
    # d is stored column by column.
    cols = transpose(d) if exchange else d
    return tuple(reindex(cols[i], p) for i in q)


def marks(z, n, d):
    out = [31] if z else []
    out += [(1 << i)+((31 ^ (1 << j)) << 5)
            for i, row in enumerate(n) for j in V if row >> j & 1]
    out += [(1 << a)+(1 << b)+((31 ^ (1 << i) ^ (1 << j)) << 5)
            for u, (i, j) in enumerate(EDGES)
            for v, (a, b) in enumerate(EDGES) if d[u] >> v & 1]
    return out+[x ^ 1023 for x in out]


def main():
    classes = Counter()
    labeled = Counter()
    for z in (0, 1):
        for n in representatives(z):
            group = list(symmetries(n))
            regular = sum(not swap for _, _, swap in group)
            check(2*regular == len(group) and 14400 % regular == 0)
            rest = set(complete(n))
            while rest:
                d = min(rest)
                orbit = {image(d, *g) for g in group}
                check(orbit <= rest)
                rest -= orbit
                errors = marks(z, n, d)
                check(all(sum((-1)**((s & 31).bit_count())
                              for s in errors if s & t == t) % 3 == 0
                          for t in range(1024) if t.bit_count() <= 4))
                classes[len(errors)] += 1
                labeled[len(errors)] += len(orbit)*(14400//regular)
                print("representative", z, n, d)
    for size in sorted(classes):
        print(size, classes[size], labeled[size])
    print("total", sum(classes.values()), sum(labeled.values()))
    check(sum(classes.values()) == 20 and sum(labeled.values()) == 28196)


if __name__ == "__main__":
    main()
