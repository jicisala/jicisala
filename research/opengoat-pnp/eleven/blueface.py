"""Verify the inequalities and run the six-blue-coordinate enumeration."""
from itertools import combinations, permutations
from pathlib import Path
import json
import subprocess
import sys

from disjoint import joint20
from same import matrix
from parity import bound, dot
from ranks import check


def cases():
    rows = sorted({row[:30] for row in joint20()})
    expected = []
    for k, a, b in [(0, 13, 24), (0, 15, 27), (1, 12, 12),
                    (1, 14, 15), (2, 15, 6)]:
        expected.append((0, 0, 2, 0,
                         17, 0, 3, 6, 0, 4, 0,
                         15, 0, 66, 54, 0, 0,
                         k, 0, 0, 6, 0, 4-k, 0,
                         a, 0, b, 60-a-b, 0, 0))
    check(rows == expected)
    # The last row needs at least nine odd extensions by a blue vertex.
    check(rows[-1][22] == 2 and rows[-1][26] < 9)
    return rows[:-1]


def representatives(k):
    # Indicate the three h=1 triples first, followed by k h=3 triples.
    masks = sorted(sum(1 << i for i in t) for t in combinations(range(6), 3))
    images = []
    for p in permutations(range(6)):
        images.append({m: sum(1 << p[i] for i in range(6) if m >> i & 1)
                       for m in masks})
    seen = set()
    for first in combinations(masks, 3):
        for rest in combinations([m for m in masks if m not in first], k):
            if (first, rest) in seen:
                continue
            yield first+rest
            for image in images:
                seen.add((tuple(sorted(image[m] for m in first)),
                          tuple(sorted(image[m] for m in rest))))


def inequalities(d, certificates, profiles):
    A, B, m, V, K = matrix((d, 5, 6-d), (0, 1, 0))
    ids = [j for j, (s, x, y) in enumerate(V)
           if sum(s) >= 3 and (s[1] == 0 or s == (0, 5, 0))]
    K += [[int(i == j) for i in range(len(V))] for j in ids]
    matrix_rows = K+A
    rhs = [0]*len(K)+B
    for sparse in certificates:
        w = [0]*len(rhs)
        for j, v in sparse:
            check(type(j) is int and type(v) is int and 0 <= j < len(w))
            check(w[j] == 0 and v != 0)
            w[j] = v
        z = bound(matrix_rows, rhs, m+len(K), w, [0]*len(V))
        offsets = [z+dot(w[:30], q) for q in profiles]
        table = dict(zip((V[i] for i in ids), w[30:len(K)], strict=True))
        coeff = []
        for k in range(3, 7):
            for x in range(k+1):
                for y in range(12-k):
                    if (x+y) % 2 == 0:
                        continue
                    for i in range(3):
                        key = ((i, 0, k-i), x, y)
                        if k == 6:
                            key = ((0, 5, 0), y, x)
                        coeff.append(table.get(key, 0))
        check(max(map(abs, offsets))+42*max(map(abs, coeff)) < 2**63)
        yield (d, *offsets, *coeff)


def prepare(profiles):
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    rows = [w for d, block in enumerate(data, 1)
            for w in inequalities(d, block, profiles)]
    yield (len(rows),)
    yield from rows
    for k in (0, 1):
        reps = list(representatives(k))
        check(len(reps) == (7, 48)[k])
        yield (len(reps),)
        yield from reps


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass the path of the compiled blueface program')
    profiles = cases()
    lines = [' '.join(map(str, row)) for row in prepare(profiles)]
    subprocess.run([str(Path(sys.argv[1]).resolve())],
                   input='\n'.join(lines)+'\n', text=True, check=True)
