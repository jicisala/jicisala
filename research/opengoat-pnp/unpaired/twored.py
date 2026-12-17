"""Two reds, all mixed triples of correct parity.
Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""

from collections import defaultdict, Counter
from itertools import combinations, permutations, product


# For each suffix of length k, index all graphs by their degree residues.
suffix = [defaultdict(list) for k in range(7)]
for k in range(1, 7):
    edges = list(combinations(range(k), 2))
    for h in range(1 << len(edges)):
        degrees = [0]*k
        chosen = []
        for i, (a, b) in enumerate(edges):
            if (h >> i) & 1:
                degrees[a] += 1
                degrees[b] += 1
                chosen.append((8-k+a, 8-k+b))
        suffix[k][tuple(x % 3 for x in degrees)].append(chosen)

# Vertex 0 has minimum triple degree. Its link has seven vertices.
first = []
clique = set(combinations(range(1, 5), 2))
full = set(combinations(range(1, 8), 2))
bip = {(i, j) for i in range(1, 4) for j in range(4, 7)}
prism = (set(combinations(range(1, 4), 2)) | set(combinations(range(4, 7), 2))
         | {(1, 4), (2, 5), (3, 6)})
for row in [set(), clique, bip, prism]:
    first.extend([row, full-row])


def canonical(triples, degrees):
    cells = [[i for i in range(8) if degrees[i] == v] for v in sorted(set(degrees))]
    best = None
    for p in product(*(permutations(cell) for cell in cells)):
        m = [0]*8
        for j, i in enumerate(sum(p, ())):
            m[i] = j
        sig = tuple(sorted(tuple(sorted(m[i] for i in t)) for t in triples))
        if best is None or sig < best:
            best = sig
    return best


def records(i, pairs, triples):
    if i == 7:
        degrees = [sum(v in t for t in triples) for v in range(8)]
        if len(triples) % 3 == 1 and degrees[0] == min(degrees):
            yield tuple(sorted(degrees)), canonical(triples, degrees)
        return
    z = tuple((-pairs[i, j]) % 3 for j in range(i+1, 8))
    for row in (suffix[7-i][z] if i else first):
        updated = pairs.copy()
        updated.update(row)
        yield from records(i+1, updated, triples+[(i, j, k) for j, k in row])


if __name__ == "__main__":
    survivors = sorted(set(records(0, Counter(), [])))
    for degrees, triples in survivors:
        print(degrees, ' '.join(''.join(map(str, x)) for x in triples))
    if Counter(len(t) for _, t in survivors) != {10: 1, 28: 4, 46: 1}:
        raise AssertionError
