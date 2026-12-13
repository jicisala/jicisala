"""Seven-element subsets of a maximal eight-set in the two-red branch."""

import json
from pathlib import Path

import blueeven as be
from flowproof import pred, require, system


def problem(d, r, avoid=False):
    # E, c, two classes of other blues, two classes of reds.
    sizes = (2, 1, 6-d+r, d-r, 2-r, r)
    if d < 0:
        sizes = (2, 1, 6, 0, 2, 0)
    blocks, red, low = zip(*[(p, c, l) for p, c, l in
        zip(sizes, (0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 0, 1), strict=True) if p])
    rows, b, m, states = system(2, 'custom', (blocks, red, 8), True)

    def keep(s, x, y):
        if sum(s) == 2:
            a = be.dot(s, red)
            if (x-a) % 2 or (a == 2 and (x, y) != (2, 3)):
                return False
            if ((x, y) == (2, 7)) != (s[0] == 2):
                return False
        if sum(s) == 3:
            a = be.dot(s, red)
            if pred(3, x, y) != a*(3-a) % 3:
                return False
            if (x, y) == (3, 8) and s[:2] != (2, 1):
                return False
        if d >= 0 and sum(s) == 4 and s[:2] == (2, 1):
            if avoid and (x, y) == (4, 7):
                return False
            return x % 2 == 0 and (y != 7) == bool(be.dot(s, low))
        return True

    ix = [j for j, state in enumerate(states) if keep(*state)]
    rows = [[row[j] for j in ix] for row in rows]
    states = [states[j] for j in ix]
    extra = [[int((be.dot(t, red), sum(t), x1, y1) == (s[0], sum(s), x, y))
              for t, x1, y1 in states] for s, _, opts in be.GROUPS for x, y in opts]
    if d < 0:
        rows.append([int(sum(s) == 4 and s[:2] == (2, 1) and y == 7)
                     for s, x, y in states])
        b.append(5)
    return extra+rows, [0]*18+b, m+18


def inventories():
    table = json.loads(Path(__file__).with_name('three2.json').read_text())
    return {j: z for j, z in enumerate(table[2]['remaining']) if z[7] == 1}


def cases():
    for d in (-1, 2, 1, 0):
        for r in range(max(0, d)+1):
            yield d, r, False
            if d in (0, 1):
                yield d, r, True


def verify():
    tests = json.loads(Path(__file__).with_suffix('.json').read_text())
    for d, r, avoid in cases():
        left = inventories()
        rows, b, m = problem(d, r, avoid)
        records = tests[str((d, r, avoid))]
        for record in records:
            w = be.expand(record, len(rows))
            require(min(w[m:]) >= 0)
            bound = be.dot(w, b) - 1024*min(be.combine(w, rows))
            left = {j: z for j, z in left.items() if bound+be.dot(w[:18], z) >= 0}
        print(d, r, avoid, len(records), sorted(left))
        if avoid or d in (-1, 2):
            require(not left)
        else:
            require(set(left) <= ({15, 16, 27, 37} if d == 1 else {15, 16, 25, 27, 37}))


if __name__ == '__main__':
    verify()
