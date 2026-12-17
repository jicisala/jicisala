"""Exact triples alone, two quintic modular caps. See exact3.md.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
"""
from itertools import combinations, combinations_with_replacement, permutations, product

PAIRS = list(combinations(range(5), 2))
TRIPLES = [(i, j, k, (i < 5)+(j < 5)+(k < 5))
           for i, j, k in combinations(range(10), 3)]
ROWS = [[x for x in range(32) if x.bit_count() % 3 == c] for c in range(3)]


def representatives():
    swaps = [[PAIRS.index(tuple(sorted((p[i], p[j])))) for i, j in PAIRS]
             for p in permutations(range(5))]
    for g in range(1024):
        if all(g <= sum(((g >> j) & 1) << i for i, j in enumerate(perm))
               for perm in swaps):
            yield g


def deltas(i, odd):
    r = 3-odd if i % 2 else odd
    y = (i+5-2*r) % 6
    return 2**y-2**(5-i), 2**((7-y) % 6)-2**(2+i)


DELTA = [[deltas(i, odd) for odd in range(4)] for i in range(4)]


def graphs(reps):
    for p, q in combinations_with_replacement(reps, 2):
        if (p.bit_count()-q.bit_count()) % 3:
            continue
        edges = [[0]*10 for _ in range(10)]
        for g, offset in ((p, 0), (q, 5)):
            for bit, (i, j) in enumerate(PAIRS):
                edges[offset+i][offset+j] = edges[offset+j][offset+i] = (g >> bit) & 1
        deg = [sum(row) for row in edges]
        for first in product(*(ROWS[x % 3] for x in deg[:4])):
            last = 0
            for j in range(5):
                entry = (deg[5+j]-sum((row >> j) & 1 for row in first)) % 3
                if entry == 2:
                    break
                last |= entry << j
            else:
                if (last.bit_count()-deg[4]) % 3:
                    continue
                missing = [0]*10
                for i, row in enumerate(first+(last,)):
                    for j in range(5):
                        entry = (row >> j) & 1
                        edges[i][j+5] = edges[j+5][i] = 1-entry
                        missing[i] += entry
                        missing[j+5] += entry
                yield edges, deg, missing


def sums(edges):
    p = [0]*10
    q = [0]*10
    total_p = total_q = 0
    for i, j, k, r in TRIPLES:
        f, g = DELTA[r][edges[i][j]+edges[i][k]+edges[j][k]]
        p[i] += f
        p[j] += f
        p[k] += f
        q[i] += g
        q[j] += g
        q[k] += g
        total_p += f
        total_q += g
    return p, q, total_p, total_q


def main():
    reps = list(representatives())
    tested = partial = kept = 0
    for edges, deg, missing in graphs(reps):
        tested += 1
        p, q, total_p, total_q = sums(edges)
        incident_p, incident_q = [], []
        wrong, twos = [], []
        for i, c in enumerate(missing):
            a, b = (9, 27) if i < 5 else (27, 9)
            u, v = 2*(p[i]+total_p) % 7, 2*(q[i]+total_q) % 7
            w = (2*c-u-v) % 7
            z = (-u-a*w-9*c) % 7
            if not (deg[i] <= w <= 4 and z <= c):
                break
            wrong.append(w)
            twos.append(z)
            incident_p.append(-a*w-9*c+27*z)
            incident_q.append(-b*w+18*c-27*z)
        else:
            partial += 1
            if sum(twos[:5]) != sum(twos[5:]):
                continue
            if any((2*s-8*u-sum(row)) % 63
                   for data, row in ((p, incident_p), (q, incident_q))
                   for s, u in zip(data, row)):
                continue
            kept += 1
            if any(wrong) or any(missing):
                raise ArithmeticError((edges, wrong, missing))
    print(len(reps), tested, partial, kept)
    if (len(reps), tested, partial, kept) != (34, 365592, 391, 1):
        raise ArithmeticError('unexpected counts')


if __name__ == '__main__':
    main()
