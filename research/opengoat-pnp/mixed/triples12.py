"""Two extra certificates for defects on triples, caps (6,6), p=6."""
from collections import Counter
from itertools import combinations
from math import comb
import json
from pathlib import Path
from twelve import system, certificate, SCALE


def residue(x, y):
    # From reflection at a four-set, recover the number of odd predecessors mod 3.
    r = (x + 6 - y)//2
    return (4-r if x % 2 else r) % 3


def core(mark, allowed):
    matrix, rhs, labels = system(6, 6, L=2, mark=mark, prefix=2, labels=True)
    keep = []
    for index, (s, x, y) in enumerate(labels):
        k, i = sum(s), s[0]+s[2]
        if k == 3:
            if (x,y) not in [(i,6-i), (3-i,3+i)]:
                continue
            if x != i and s[2]+s[3] != 0:
                continue
        if k == 4 and not allowed(s, residue(x,y)):
            continue
        keep.append(index)
    return [[row[i] for i in keep] for row in matrix], rhs, [labels[i] for i in keep]


def ordinary(s):
    i = s[0]+s[2]
    return (4-i if i % 2 else i) % 3


def two_blue():
    def allowed(s, o):
        if s[3] == 0 or o == ordinary(s):
            return True
        return s[3] == 1 and (o-ordinary(s)-(-1)**s[0]) % 3 == 0

    M, b, labels = core((6,2), allowed)
    for i in range(1,4):
        triple, quartet = (i,3-i,0,0), (i,3-i,0,1)
        row = [int(s == quartet and residue(x,y) != ordinary(s))
               -4*int(s == triple and x != i) for s,x,y in labels]
        M.append(row)
        b.append(0)
    cost = [int(sum(s) == 3 and x != s[0]+s[2]) for s,x,y in labels]
    return M, b, cost


def octahedron():
    # Groups 0 and 1 are the red and blue members of the three opposite pairs.
    # Vertex i is matched to vertex i+3 for i=0,1,2.
    def pattern(q):
        return tuple(sum(i//3 == j for i in q) for j in range(4))

    def odd(t):
        red = sum(i//3 % 2 == 0 for i in t)
        swapped = max(t) < 6 and len({i % 3 for i in t}) == 3
        return (red+int(swapped)) % 2

    counts = Counter((pattern(q), sum(odd(t) for t in combinations(q,3)) % 3)
                     for q in combinations(range(12),4))
    M, b, labels = core((3,3), lambda s,o: (s,o) in counts)
    for i in range(4):
        M.append([int(s == (i,3-i,0,0) and x == 3-i) for s,x,y in labels])
        b.append(comb(3,i))
    for (group, j), count in sorted(counts.items()):
        M.append([int(s == group and residue(x,y) == j) for s,x,y in labels])
        b.append(count)
    return M, b, [0]*len(labels)


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_suffix(".json").read_bytes())
    for f, limit in [(two_blue, SCALE), (octahedron, 0)]:
        M, b, c = f()
        value = certificate(M, b, c, data[f.__name__])
        print(f.__name__, len(M), len(c), value, "<", limit)
        if value >= limit:
            raise ValueError("Certificate failed")
