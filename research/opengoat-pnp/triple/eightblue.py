"""Eight blues without active all-blue four-sets. Requires oneblue.py."""
from collections import defaultdict
from functools import cache
from itertools import permutations
import subprocess
import sys
import numpy as np
from oneblue import subsets, inside, extend, relabel, projection, kernel


def orbits():
    cases = {1}
    for n in range(3, 8):
        cases = {relabel(n + 1, g) for h in cases for g in extend(n, h)}
    cases = set(filter(projection(8), cases))
    triples = subsets(8, 3)
    value = {t: 1 << j for j, t in enumerate(triples)}
    perms = np.array([[value[(1 << p[i]) | (1 << p[j]) | (1 << p[k])]
                       for i, j, k in nodes] for p in permutations(range(8))],
                     dtype=np.uint64).T.copy()
    seen = set()
    rows = [[0]]
    for h in sorted(cases):
        if h in seen:
            continue
        chosen = [i for i in range(56) if h >> i & 1]
        row = [int(x) for x in np.unique(np.bitwise_or.reduce(perms[chosen], axis=0))]
        rows.append(row)
        seen.update(row)
    print("single-red cases, orbits, labeled", len(cases), len(rows), len(seen) + 1)
    return sorted(rows, key=lambda v: (len(v), v[0]))


nodes = [[i for i in range(8) if t >> i & 1] for t in subsets(8, 3)]


def pairs(executable, rows):
    data = str(len(rows)) + "\n"
    data += "".join(str(len(v)) + " " + " ".join(map(str, v)) + "\n" for v in rows)
    run = subprocess.run([executable], input=data, text=True, capture_output=True, check=True)
    lines = run.stdout.splitlines()
    if not lines or lines.pop() != "done":
        raise RuntimeError("incomplete graph enumeration")
    grouped = defaultdict(list)
    for line in lines:
        x, y, g = map(int, line.split())
        grouped[x].append((y, g))
    print("compatible pairs", len(lines))
    return grouped


def stars(x, choices):
    # Bits 0..55 index blue triples, 56..83 index blue pairs.
    one, two = 0, x
    for i, e in enumerate(subsets(8, 2)):
        deg = sum(1 for j, t in enumerate(subsets(8, 3)) if t & e == e and x >> j & 1)
        if deg % 3 == 1:
            one |= 1 << (56 + i)
        if deg % 3 == 2:
            two |= 1 << (56 + i)
    labels = [y | (g << 56) for y, g in choices]
    sums = defaultdict(list)
    for i, a in enumerate(labels):
        for j in range(i, len(labels)):
            b = labels[j]
            sums[a ^ b, a & b].append((i, j))
    for (p, q), left in sums.items():
        zero = ~(p | q)
        # Residue masks of the target minus the first two labels.
        r = (zero & one) | (p & two) | (q & ~(one | two))
        t = (zero & two) | (p & ~(one | two)) | (q & one)
        right = sums.get((r, t), ())
        for i, j in left:
            for k, l in right:
                if j <= k:
                    yield [choices[h] for h in (i, j, k, l)]


Y = np.arange(256, dtype=np.int32)
S = np.bitwise_count(Y).astype(np.int32)
T = [inside(int(y), subsets(8, 3)) for y in Y]
E = [inside(int(y), subsets(8, 2)) for y in Y]
J = Y[(S == 3) | (S == 4)]
L = (((J & Y[:, None]) == J) * np.where(S[J] == 3, 4 - S[:, None], 1)) % 7


@cache
def pair_test(x, y, graph):
    a = np.array([(x & u).bit_count() for u in T])
    b = np.array([(y & u).bit_count() for u in T])
    g = np.array([(graph & u).bit_count() for u in E])
    red = ((4 - S) * a) % 3 + ((4 - S) * b) % 3
    active = ((3 - S) * (g - a - b)) % 3
    if np.any(active == 2):
        raise RuntimeError("invalid graph")
    blue = sum(active[Y ^ (1 << j)] * ((Y >> j) & 1) for j in range(8))
    d = np.where(active == 0, 2 - red + blue, red + S - blue)
    delta = (d - 2) % 3
    if np.any(delta[S < 3]):
        raise RuntimeError("unexpected low layer")
    if not np.any(delta):
        return True
    a = L[:, delta[J] != 0]
    w = kernel(a[delta == 0])
    rows = (a[delta != 0] @ w) % 7
    tags = {}
    for row, r in zip(rows, delta[delta != 0]):
        nz = np.flatnonzero(row)
        if not len(nz):
            return False
        v = int(row[nz[0]])
        key = ((row * pow(v, -1, 7)) % 7).tobytes()
        tag = (v in (1, 2, 4)) == (r == 1)
        if tags.setdefault(key, tag) != tag:
            return False
    return True


def verify(executable):
    rows = orbits()
    grouped = pairs(executable, rows)
    mixed = sum(1 << i for i, t in enumerate(subsets(8, 3)) if t & 15 and t & 240)
    count = kept = 0
    for x, choices in grouped.items():
        for star in stars(x, choices):
            count += 1
            if all(pair_test(x, y, graph) for y, graph in star):
                kept += 1
                if x != mixed or (0, 0) not in star:
                    raise RuntimeError("unresolved star")
    print("stars, final stars", count, kept)


if __name__ == "__main__":
    verify(sys.argv[1])
