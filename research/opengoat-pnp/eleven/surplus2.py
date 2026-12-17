"""Final counts, assuming the inventory, height, graph and star checks."""
import json
from pathlib import Path

import excess2
import graph2
from flowproof import require

def counts():
    data = json.loads(Path(__file__).with_name('three2.json').read_text())
    high = set().union(*graph2.EXPECTED)
    out = []
    for i, record in enumerate(data):
        for j, z in enumerate(record['remaining']):
            if z[7] or (i, j) in excess2.CASES:
                continue
            if z[1]:
                require(i == 2)
                if j not in high:
                    continue
            W = z[2]+z[3]+z[6]
            V = sum(z[8:11])
            out.append((i, j, z[1], W, V))
    require(len(out) == 28)
    for i, q, target in ((0, 0, (7, 13, 6)), (1, 0, (4, 22, 39)),
                         (2, 0, (9, 13, 18)), (2, 1, (8, 25, 45))):
        selected = [(j, w, v) for a, j, b, w, v in out if (a, b) == (i, q)]
        actual = len(selected), min(w for j,w,v in selected), min(3*w-v for j,w,v in selected)
        require(actual == target)
        print(i, q, actual, [j for j,w,v in selected])
    require(all(3*w-v != 6 or (i,j) == (0,0) for i,j,q,w,v in out))

if __name__ == '__main__':
    counts()
