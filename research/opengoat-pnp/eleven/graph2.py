"""Three blue errors with a unique high pair and two red singletons."""
from pathlib import Path
import json
import blueeven as be
from flowproof import pred, require, system

# Blue block sizes, high pair, low pairs. Reds form the final block.
SHAPES = (
    ((2, 2, 2, 3), (2, 2), ((0, 0), (1, 1))),
    ((1, 1, 1, 2, 4), (0, 2), ((0, 1), (3, 3))),
    ((1, 1, 1, 1, 5), (1, 2), ((0, 1), (2, 3))),
)
EXPECTED = (
    (10, 12, 23, 34),
    (10, 12, 23, 30, 32, 34, 35, 38),
    (10, 12, 23, 34, 38),
)

def inventories():
    data = json.loads(Path(__file__).with_name('three2.json').read_text())
    return {i: z for i, z in enumerate(data[2]['remaining']) if z[1] and not z[7]}

def model(h):
    sizes, high, low = SHAPES[h]
    P = sizes+(2,)
    C = (0,)*len(sizes)+(1,)
    rows, rhs, m, states = system(2, 'custom', (P, C, 8), True)

    def keep(t, x, y):
        if y > 7:
            return False
        if sum(t) == 2:
            pair = tuple(j for j, n in enumerate(t) for _ in range(n))
            if pair == high:
                return (x, y) == (2, 7)
            if pair in low:
                return (x, y) == (2, 1)
            return (x, y) == (t[-1], 5-t[-1])
        return sum(t) != 3 or pred(3, x, y) == t[-1]*(3-t[-1]) % 3

    ix = [j for j, u in enumerate(states) if keep(*u)]
    rows = [[r[j] for j in ix] for r in rows]
    states = [states[j] for j in ix]
    extra = [[int((sum(t), t[-1], a, b) == (sum(s), s[0], x, y))
              for t, a, b in states] for s, _, opts in be.GROUPS for x, y in opts]
    return extra+rows, [0]*len(extra)+rhs, len(extra)+m

def verify():
    inputs = inventories()
    require(len(inputs) == 16)
    cuts = json.loads(Path(__file__).with_suffix('.json').read_text())
    for h, records in enumerate(cuts):
        rows, rhs, m = model(h)
        left = list(inputs)
        for record in records:
            w = be.expand(record, len(rows))
            require(min(w[m:]) >= 0)
            total = [0]*len(rows[0])
            for j, k in record:
                total = [v+k*c for v, c in zip(total, rows[j], strict=True)]
            gap = be.dot(w, rhs)-1024*min(total)
            left = [j for j in left if gap + be.dot(w[:18], inputs[j]) >= 0]
        print(h, len(inputs), len(records), left)
        require(tuple(left) == EXPECTED[h])
    require(len(cuts) == len(SHAPES))

if __name__ == '__main__':
    verify()
