"""Finite row tests for parity55.md. Published by 宋尚儒 (Shangru Song).
Proof and program by OpenAI Codex. Python 3.10+, standard library.
"""
from collections import Counter
from itertools import combinations, product

MU = (1, 2, 4)
POINTS = (1, 2, 4, 8, 16)
EDGES = [i+j for i, j in combinations(POINTS, 2)]


def check(ok):
    if not ok:
        raise ArithmeticError("failed check")


def graphics():
    shapes = Counter()
    for values in product((0, *MU), repeat=10):
        if any(sum(w for e, w in zip(EDGES, values) if i & e) % 7
               for i in POINTS):
            continue
        edges = {e: w for e, w in zip(EDGES, values) if w}
        degrees = sorted(sum(bool(e & i) for e in edges) for i in POINTS)
        if len(edges) == 6:
            check(degrees == [0, 3, 3, 3, 3])
            for i in POINTS:
                labels = sorted(w for e, w in edges.items() if e & i)
                check(not labels or labels == list(MU))
        elif len(edges) == 9:
            check(degrees == [3, 3, 4, 4, 4])
        else:
            check(not edges)
        shapes[len(edges)] += 1
    check(shapes == {0: 1, 6: 30, 9: 60})
    print("Star-sum graphs by number of edges", sorted(shapes.items()))


def row_test():
    # The sixth value among the first six is the value at the isolated bit.
    H = {3: 1, 12: 1, 5: 2, 10: 2, 6: 4, 9: 4}
    tested = accepted = 0
    for small in product((1, 2), repeat=6):
        for cross in product(MU, repeat=4):
            tested += 1
            q = dict(zip((0, *POINTS), small))
            q.update(zip((i+16 for i in POINTS[:4]), cross))
            # At a marked triple Y, q(Y)=4H(Y minus 16).
            for i, j in combinations(POINTS[:4], 2):
                q[i+j] = (4*H[i+j] - q[i+16] - q[j+16]
                          + q[i] + q[j] + q[16] - q[0]) % 7
            if not all(x in MU for x in q.values()):
                continue
            for s in range(32):
                pts = [i for i in POINTS if s & i]
                value = q[0] + sum(q[i]-q[0] for i in pts)
                value += sum(q[i+j]-q[i]-q[j]+q[0]
                             for i, j in combinations(pts, 2))
                # R=q-3 z H on the Boolean cube.
                value -= 3*H.get(s-16, 0)
                if value % 7 not in MU:
                    break
            else:
                accepted += 1
                check(small == (1, 2, 2, 2, 2, 1))
    check(tested == 5184 and accepted == 1)
    print("Quadratic rows tested and accepted", tested, accepted)


if __name__ == "__main__":
    graphics()
    row_test()
