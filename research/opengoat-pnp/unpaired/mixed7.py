"""Check the seven-coordinate output and the five-blue criterion.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex. See mixed7.md.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from sys import argv

BLUE = (1, 2, 8, 16, 32, 64)
RED = 4
RANKS = {4*(9*y + 3*z + x) + t
         for x in range(3) for y in range(3)
         for z in range(y, 3) for t in range(4)}


def need(test, detail):
    if not test:
        raise ValueError(detail)


def verify(rank, text):
    h = list(map(int, text))
    need(len(h) == 128 and h[RED] == 1 and not any(h[i] for i in BLUE), text)

    def key(i, j):
        y, z = sorted((h[RED+i], h[RED+j]))
        return 4*(9*y + 3*z + h[i+j]) + h[RED+i+j]

    need(rank == key(1, 2) == min(key(i, j) for i, j in combinations(BLUE, 2)), text)
    f, g, diff_f, diff_g = [], [], [], []
    for s, x in enumerate(h):
        m = s.bit_count()
        need(x <= min(5, m), (s, x))
        d = sum((x ^ h[s ^ j]) & 1 for j in (*BLUE, RED) if s & j)
        y = (x + 4 - 2*d) % 6
        need(y <= 10 - m, (s, y))
        f.append(1 << x)
        g.append(1 << (m-x))
        diff_f.append(f[-1] - (1 << y))
        diff_g.append(g[-1] - (1 << (10-m-y)))
    # Independent, in-place subset inversion.
    for values, cap in ((f, 4), (g, 6), (diff_f, 3), (diff_g, 5)):
        for j in (*BLUE, RED):
            for s in range(128):
                if s & j:
                    values[s] -= values[s ^ j]
        need(all(v % 63 == 0 for s, v in enumerate(values)
                 if s.bit_count() > cap), (cap, text))

    # Count every possible deletion of a single blue leaving a standard five.
    count = sum(all(x == 0 for s, x in enumerate(h) if not s & (j | RED))
                for j in BLUE)
    need(count, ('No standard five-set', rank, text))
    return count


def main(path):
    stats, leaves = {}, Counter()
    total = None
    hist = Counter()
    for line in Path(path).read_text(encoding='ascii').splitlines():
        row = line.split()
        if row[0] == 'done':
            rank, *values = map(int, row[1:])
            need(len(values) == 7 and rank not in stats, row)
            stats[rank] = values
        elif row[0] == 'leaf':
            _, r, text = row
            rank = int(r)
            need(rank in RANKS, rank)
            hist[rank, verify(rank, text)] += 1
            leaves[rank] += 1
        elif row[0] == 'Complete':
            need(total is None, row)
            total = tuple(map(int, row[1:]))
        else:
            raise ValueError(row)
    need(stats.keys() == RANKS, stats.keys() ^ RANKS)
    need(all(v[-1] == leaves[r] for r, v in stats.items()), leaves)
    need(total == (72, sum(leaves.values())) and sum(leaves.values()) > 0, total)
    print('Vertices edges trials triangles joins tetrahedra leaves')
    print(*(sum(v) for v in zip(*stats.values())))
    print('Rank number_of_standard_fives leaves')
    for (rank, n), value in sorted(hist.items()):
        print(rank, n, value)


if __name__ == '__main__':
    main(argv[1])
