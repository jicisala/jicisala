"""Limits on eight-set powers when two vertices are red and three pairs differ."""

from itertools import product
from pathlib import Path
import json

import blueeven as be
from flowproof import pred, require, system


def marked(rr, mode):
    # One triple, two triples with a shared blue pair, or both reds and one blue.
    blocks = ((3, 6, 2), (2, 2, 5, 2), (1, 8, 2))[mode]
    colors = (0,)*(len(blocks)-1)+(1,)
    rows, rhs, m, states = system(2, 'custom', (blocks, colors, 8), True)

    def keep(s, x, y):
        r = s[-1]
        if sum(s) == 2:
            if (x-r) % 2 or (r == 2 and (x, y) != rr):
                return False
        return sum(s) != 3 or pred(3, x, y) == r*(3-r) % 3

    ix = [j for j, t in enumerate(states) if keep(*t)]
    states = [states[j] for j in ix]
    extra = []
    for (r, w), _, options in be.GROUPS:
        for u, v in options:
            extra.append([int(sum(s) == r+w and s[-1] == r and (x, y) == (u, v))
                          for s, x, y in states])
    if mode == 2:
        extra.append([int(s == (1, 0, 2) and (x, y) == (0, 7)) for s, x, y in states])
    else:
        triple = (3, 0, 0) if mode == 0 else (2, 1, 0, 0)
        extra.append([int(sum(s) == s[0] == 2 and (x, y) == (2, 7))
                      for s, x, y in states])
        extra.append([int(s == triple and (x, y) == (3, 8)) for s, x, y in states])
    return (extra+[[row[j] for j in ix] for row in rows], [0]*len(extra)+rhs,
            m+len(extra), len(extra))


def candidates(zs, mode):
    for j, z in enumerate(zs):
        if mode == 2:
            if z[14]:
                yield j, z+[1]
        elif z[7] >= mode+1:
            yield j, z+[mode, mode+1]


def verify():
    path = Path(__file__)
    profiles = json.loads((path.parent/'three2.json').read_text())
    tests = json.loads(path.with_suffix('.json').read_text())
    for i, (block, rr) in enumerate(zip(profiles, [(0, 1), (0, 7), (2, 3)], strict=True)):
        zs = block['remaining']
        possible = set(range(len(zs)))
        for mode in (0, 1, 2):
            cases = list(candidates(zs, mode))
            if not cases:
                continue
            rows, rhs, m, n = marked(rr, mode)
            for record in tests[str((i, mode))]:
                weights = be.expand(record, len(rows))
                require(min(weights[m:]) >= 0)
                bound = be.dot(weights, rhs)-1024*min(be.combine(weights, rows))
                cases = [(j, target) for j, target in cases
                         if bound+be.dot(weights[:n], target) >= 0]
            if mode < 2:
                require(not cases)
            else:
                for j, z in candidates(zs, mode):
                    if (j, z) not in cases:
                        possible.discard(j)
        possible = [j for j in possible if zs[j][7] <= 1 and zs[j][7] <= zs[j][1]]
        print(rr, len(zs), len(possible), sum(zs[j][7] for j in possible))


if __name__ == '__main__':
    verify()
