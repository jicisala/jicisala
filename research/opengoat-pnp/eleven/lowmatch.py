"""A high complementary exponent forces the two low errors to be disjoint."""
from pathlib import Path
import json
import blueeven as be
from flowproof import pred, require, system

# Blocks are the common endpoint, the two leaves, other blues and reds.
HIGH = ((0, 2, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (0, 0, 2, 0))

def model(i):
    rr = [(0, 7), (2, 3)][i-1]
    blocks = ((1, 2, 6, 2), (0, 0, 0, 1), 8)
    rows, b, m, states = system(2, 'custom', blocks, True)
    def keep(s, x, y):
        a = s[-1]
        if sum(s) == 2:
            if (x-a) % 2 or (a == 2 and (x, y) != rr):
                return False
            if i == 1 and (x, y) == (2, 7):
                return False
            return (s == (1, 1, 0, 0)) == ((x, y) == (2, 1))
        return sum(s) != 3 or pred(3, x, y) == a*(3-a) % 3

    ix = [j for j, u in enumerate(states) if keep(*u)]
    rows = [[row[j] for j in ix] for row in rows]
    states = [states[j] for j in ix]
    extra = [[int((sum(t), t[-1], u, v) == (sum(s), s[0], x, y))
              for t, u, v in states] for s, _, opts in be.GROUPS for x, y in opts]
    if i == 2:
        extra += [[int(s == t and (x, y) == (2, 7)) for s, x, y in states]
                  for t in HIGH]
    return extra+rows, [0]*len(extra)+b, len(extra)+m, len(extra)

def cases(i):
    data = json.loads(Path(__file__).with_name('three2.json').read_text())
    for z in data[i]['remaining']:
        if z[1] != i-1:
            continue
        require(z[:2] == [2, i-1])
        if i == 1:
            yield z
        else:
            for j in range(4):
                yield z+[int(h == j) for h in range(4)]

def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for i in (1, 2):
        rows, b, m, n = model(i)
        left = list(cases(i))
        size = len(left)
        for record in data[str(i)]:
            w = be.expand(record, len(rows))
            require(min(w[m:]) >= 0)
            gap = be.dot(w, b) - 1024*min(be.combine(w, rows))
            left = [z for z in left if gap + be.dot(w[:n], z) >= 0]
        print(i, size, len(data[str(i)]), len(left))
        require(not left)

if __name__ == '__main__':
    verify()
