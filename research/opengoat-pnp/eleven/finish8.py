"""Eliminate the last three-error cases on eight red vertices."""

from pathlib import Path
import json

import blueeven as be
import outer8
import partner8 as p
from red8 import check


def candidates():
    earlier = p.main()
    p.r.DATA['outer'] = json.loads(Path(outer8.__file__).with_suffix('.json').read_bytes())
    survivors = outer8.run(earlier)
    out = set()
    for z in survivors:
        check(z[34:41] == (1, 0, 4, 0, 1, 0, 0))
        check(z[121:128] == (0, 0, 0, 6, 0, 14, 0))
        check(z[135] == z[129] == 1)
        check(z[159] > z[133])
        for k in (3, 4):
            out.add(p.short(z)+(1, k, 0, k-3, 6-k, 0, 1))
    return sorted(out)


def model(disjoint):
    # The first five blocks are E, u, v, the new endpoint(s), other reds.
    sizes = (2, 1, 1, 1+disjoint, 3-disjoint, 1, 2)
    colors = (1, 1, 1, 1, 1, 0, 0)

    def collapse(t):
        return (*t[:3], t[3]+t[4], *t[-2:])

    def keep(t, x, y):
        k = sum(t)
        s = collapse(t)
        blues = s[4]+s[5]
        if k == 2:
            if t[0] == 2:
                return (x, y) == (0, 7)
            other = t[3] == 2 if disjoint else t[2] and t[3]
            if (t[1] and t[2]) or other:
                return (x, y) == (0, 1)
            return (x, y) == (2-blues, 3+blues)
        if k == 3:
            if s[0] == 2:
                if s[1]:
                    return (x, y) == (2, 7)
                if s[4]:
                    return (x, y) == (0, 7)
                if s[5]:
                    return (x, y) == (3, 6)
                return (x, y) in ((1, 6), (0, 5))
            if s[1]:
                if blues == 0:
                    return (x, y) in ((2, 1), (3, 2))
                if blues == 2:
                    return (x, y) in ((1, 4), (2, 3))
                if s[2] and s[4]:
                    return (x, y) == (0, 1)
                if s[0] == 0 and s[4] and x % 2:
                    return False
            if blues == 1:
                return (x, y) in ((0, 1), (1, 4), (2, 3))
            if blues == 2:
                return ((x, y) in ((1, 4), (2, 3))
                        or (s[0] and s[5] == 2 and (x, y) == (3, 6)))
            if blues == 3:
                return (x, y) == (1, 6)
            return (x, y) in ((1, 0), (1, 6), (2, 1), (3, 2))
        if s == (2, 1, 0, 0, 1, 0):
            return (x, y) == (4, 7)
        return True

    _, _, _, base, counts = p.model(0, 2)
    index = {v: j for j, v in enumerate(base)}
    rows, rhs, m, states = p.eight56.system(sizes, colors)
    ix = [j for j, v in enumerate(states) if keep(*v)]
    for j, row in enumerate(rows):
        rows[j] = [row[t] for t in ix]
    js = [index[collapse(s), x, y] for i in ix for s, x, y in (states[i],)]
    extra = [[row[t] for t in js] for row in counts]
    return extra+rows, [0]*len(extra)+rhs, m+len(extra), len(extra)


def verify(disjoint, targets, records):
    rows, b, m, n = model(disjoint)
    left = targets
    for record in records:
        w = be.expand(record, len(rows))
        check(min(w[m:]) >= 0)
        vals = [0]*len(rows[0])
        for i, a in record:
            for j, v in enumerate(rows[i]):
                if v:
                    vals[j] += a*v
        gap = be.dot(w, b)-1024*min(vals)
        left = [v for v in left if gap+be.dot(w[:n], v) >= 0]
    print('disjoint', disjoint, 'inputs', len(targets), 'weights', len(records), 'remaining', len(left))
    check(not left)


if __name__ == '__main__':
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    targets = candidates()
    for i in (0, 1):
        verify(i, targets, data[str(i)])

