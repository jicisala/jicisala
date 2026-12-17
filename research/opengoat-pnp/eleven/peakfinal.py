"""No eight-set attains exponent eight with two reds and three errors."""

from pathlib import Path
import json

import blueeven as be
from flowproof import pred, require, system


# Block sizes, two low pairs, high pair, number of blocks in T.
LAYOUTS = (
    ((2, 1, 1, 2, 3, 2), ((1, 2), (3, 3)), (0, 0), 2),
    ((1, 1, 1, 2, 4, 2), ((0, 2), (3, 3)), (0, 1), 3),
    ((1, 1, 1, 1, 5, 2), ((0, 2), (1, 3)), (0, 1), 3),
    ((1, 1, 1, 1, 1, 4, 2), ((0, 3), (2, 4)), (0, 1), 3),
    ((1, 1, 1, 1, 2, 3, 2), ((0, 3), (4, 4)), (0, 1), 3),
    ((1, 1, 1, 1, 1, 4, 2), ((0, 3), (1, 4)), (0, 1), 3),
)


def model(mode):
    sizes, low, high, n = LAYOUTS[mode]
    colors = (0,)*(len(sizes)-1)+(1,)
    rows, rhs, m, states = system(2, 'custom', (sizes, colors, 8), True)

    def keep(s, x, y):
        k = sum(s)
        if k == 2:
            pair = tuple(i for i, v in enumerate(s) for _ in range(v))
            if pair == high:
                return (x, y) == (2, 7)
            if pair in low:
                return (x, y) == (2, 1)
            return (x, y) == (s[-1], 5-s[-1])
        if k == 3:
            return (pred(3, x, y) == s[-1]*(3-s[-1]) % 3 and
                    (sum(s[:n]) == 3) == ((x, y) == (3, 8)))
        if k == 4 and sum(s[:n]) == 3:
            return x % 2 == 0 and (mode != 0 or y == 7)
        return True

    ix = [j for j, v in enumerate(states) if keep(*v)]
    for j, row in enumerate(rows):
        rows[j] = [row[k] for k in ix]
    states = [states[j] for j in ix]

    # The first eighteen prescribed counts are the inventory entries.
    extra = [[int((sum(t), t[-1], u, v) == (sum(s), s[0], x, y))
              for t, u, v in states] for s, _, opts in be.GROUPS for x, y in opts]
    near = sorted(set(s for s, x, y in states if sum(s) in (4, 5)
                      and sum(s[:n]) == 3))
    where = [s for s in near if sum(s) == 4]
    extra += [[int(s == q and y != 7) for s, x, y in states] for q in where]

    # At most one deficient vertex, and at least one (4,7) extension.
    rows.append([int(s in where and y != 7) for s, x, y in states])
    rows.append([-int(s in where and (x, y) == (4, 7)) for s, x, y in states])
    rhs += [1, -1]

    for q in near:
        k = sum(q)
        lo, hi = [], []
        for s, x, y in states:
            if s == q:
                p = pred(k, x, y)
                lo.append(1+(p-1) % 3 if k == 4 else p)
                hi.append(-(4-(4-p) % 3 if k == 4 else 3-(3-p) % 3))
            else:
                count = 0
                if sum(s) == k-1 and all(u <= v for u, v in zip(s, q)):
                    i = next(i for i in range(len(s)) if s[i] != q[i])
                    count = (sizes[i]-s[i])*(x % 2)
                lo.append(-count)
                hi.append(count)
        rows.extend([lo, hi])
        rhs.extend([0, 0])
    return extra+rows, [0]*len(extra)+rhs, len(extra)+m, len(extra)


def cases(mode, n):
    data = json.loads(Path(__file__).with_name('three2.json').read_text())
    for j in (15, 16, 27, 37):
        z = data[2]['remaining'][j]
        yield z+[0]*(n-18)
        if mode:
            for k in range(n-18):
                yield z+[int(t == k) for t in range(n-18)]


def verify_mode(mode, records):
    rows, b, m, n = model(mode)
    left = list(cases(mode, n))
    size = len(left)
    sparse = [[(i, v) for i, v in enumerate(r) if v] for r in rows]
    for record in records:
        w = be.expand(record, len(rows))
        require(min(w[m:]) >= 0)
        result = [0]*len(rows[0])
        for i, c in record:
            for j, a in sparse[i]:
                result[j] += c*a
        gap = be.dot(w, b)-1024*min(result)
        left = [z for z in left if gap+be.dot(w[:n], z) >= 0]
    print(mode, size, len(records), len(left))
    require(not left)


if __name__ == '__main__':
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for i in range(len(LAYOUTS)):
        verify_mode(i, data[str(i)])
