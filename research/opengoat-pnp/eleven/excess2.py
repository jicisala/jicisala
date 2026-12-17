"""Mark a blue singleton when every blue error has state (2,1)."""
import json
from collections import defaultdict
from pathlib import Path
import blueeven as be
import few
from flowproof import require, pred, system

CASES = ((0, 7), (2, 44), (2, 46))

def table(i, j):
    path = Path(__file__).with_name('three2.json')
    z = json.loads(path.read_text())[i]['remaining'][j]
    rr = ((0, 1), (0, 7), (2, 3))[i]
    require(z[1] == 0)
    states = be.population(rr)[-1]
    _, keep = be.reduced(states)
    low = {states[k]: n for k, n in be.known(states, keep, z).items()}
    return rr, low

def stars(low):
    g = few.triple_states(low)
    excess = (3*sum(n for x, y, n in g[0] if x%2)
              - sum(n for x, y, n in g[1] if x%2 == 0))
    L, P = [sum(few.R(x, y)*n for (s, x, y), n in low.items() if sum(s) == k)
            for k in (1, 2)]
    pools = []
    for i, total in enumerate((28, 16)):
        pool = defaultdict(list)
        for choice in few.bounded(g[i], total):
            entries = list(zip(g[i], choice, strict=True))
            value = sum(few.R(x, y)*n for (x, y, _), n in entries)
            count = sum(n for (x, y, _), n in entries if x%2 != i)
            pool[count%3, value].append((count, choice))
        pools.append(pool)
    for d in range(low[(0, 2), 2, 1]+1):
        target = P+5*(100-9*d)-6*L+66
        for j, (x, y, n) in enumerate(g[2]):
            if not n:
                continue
            last = tuple(int(j == k) for k in range(len(g[2])))
            for (r, t), values in pools[1].items():
                if r != 2*(x%2):
                    continue
                key = (x%2, target-few.R(x, y)-t)
                for u, a in pools[0].get(key, []):
                    for v, b in values:
                        if 0 <= 2*u-v <= excess:
                            yield (d, *a, *b, *last)

def model(rr):
    rows, rhs, m, states = system(2, 'custom', ((1, 2, 8), (0, 1, 0), 8), True)

    def keep(t, x, y):
        a = t[1]
        if sum(t) == 2:
            return ((x-a)%2 == 0 and (a != 2 or (x, y) == rr)
                    and (rr == (2, 3) or (x, y) != (2, 7)))
        return sum(t) != 3 or pred(3, x, y) == a*(3-a)%3

    ix = [k for k, u in enumerate(states) if keep(*u)]
    states = [states[k] for k in ix]
    rows = [[r[k] for k in ix] for r in rows]
    extra = [[int(k == j) for k in range(len(states))]
             for j, (t, x, y) in enumerate(states) if sum(t) <= 3]
    return extra+rows, [0]*len(extra)+rhs, len(extra)+m, states

def small(low, labels, star):
    d = star[0]
    keys = [(a, x, y) for a, row in enumerate(few.triple_states(low)) for x, y, n in row]
    through = dict(zip(keys, star[1:], strict=True))
    out = []
    for (t, a, u), x, y in labels:
        k = t+a+u
        if k > 3:
            continue
        count = low[(a, t+u), x, y]
        if k == 3:
            marked = through[a, x, y]
        elif k == 2 and not a:
            marked = {(2, 1): d, (2, 7): 0, (0, 5): 8-d}[x, y]
        elif k == 2:
            marked = 2 if a == 1 else 0
        else:
            marked = int(k == 1 and not a)
        out.append(marked if t else count-marked)
    require(min(out) >= 0 and sum(out) == 232)
    return out

def target(low):
    return [2*low[(0, 2), 2, 1]]+[
        (3-a)*n for a, row in enumerate(few.triple_states(low)) for x, y, n in row]

def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for (i, j), (records, c) in zip(CASES, data, strict=True):
        rr, low = table(i, j)
        rows, b, m, labels = model(rr)
        pairs = [(v, small(low, labels, v)) for v in stars(low)]
        size = len(pairs)
        for record in records:
            w = be.expand(record, len(rows))
            require(min(w[m:]) >= 0)
            gap = be.dot(w, b)-1024*min(be.combine(w, rows))
            pairs = [(v, z) for v, z in pairs if gap+be.dot(w[:len(z)], z) >= 0]
        print(i, j, size, len(pairs), len(records))
        require(all(type(x) is int for x in c))
        require(not pairs or be.dot(c, target(low)) < 9*min(be.dot(c, v) for v, z in pairs))

if __name__ == '__main__':
    verify()
