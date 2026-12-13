"""Rank-three restrictions when there are two red vertices."""

from collections import Counter
from pathlib import Path
import json

import blueeven as be
from few import mod7_test
from flowproof import require


def initial(rr, data):
    model = be.population(rr)
    rows, rhs, m, labels = model
    _, keep = be.reduced(labels)
    count = 3-int(rr[0] == 0)
    p = [int(j == keep[0]) for j in range(len(labels))]
    blue = [int(j in keep[:2]) for j in range(len(labels))]
    be.bounds(rows+[p], rhs+[1], m, labels, blue, count, data['small'])
    caps = []
    for j, (upper, weights) in zip(keep, data['caps'], strict=True):
        require(type(upper) is int and upper >= 0)
        goal = [int(i == j) for i in range(len(labels))]
        be.bounds(rows+[blue], rhs+[count], m, labels, goal, upper, weights)
        caps.append(upper)
    equations = be.equations(rows, rhs, m, keep, data['equations'])
    tests = mod7_test(*model)
    low = []
    raw = 0
    for z in be.profiles(rr, 221, caps, equations):
        if z[0]+z[1] != count:
            continue
        raw += 1
        row = be.known(labels, keep, z)
        if all((r[-1]+sum(r[j]*v for j,v in row.items())) % 7 == 0 for r in tests):
            low.append(row)
    return model, raw, low


def finish(rr, data, model, raw, low):
    labels = model[-1]
    _, keep = be.reduced(labels)
    tests = be.cut_table(model, data['global'])
    basic = [row for row in low if be.passes(row, tests)]
    marked = be.red_rows(labels)
    tests = be.cut_table(marked, data['red'])
    divisions = 0
    out = []
    for row in basic:
        splits = list(be.splits(labels, marked[-1], row))
        divisions += len(splits)
        if any(be.passes(part, tests) for part in splits):
            out.append(tuple(row[j] for j in keep))
    require(all(z[0] >= 2 for z in out))
    print(rr, raw, len(low), len(basic), divisions, len(out))
    return sorted(out)


def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for rr, block in zip(((0, 1), (0, 7), (2, 3)), data, strict=True):
        out = finish(rr, block, *initial(rr, block))
        print(Counter(z[:2] for z in out))
        require(out == [tuple(z) for z in block['remaining']])


if __name__ == '__main__':
    verify()
