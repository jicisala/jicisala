"""Verify six-set restrictions and test their seven-set extensions.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex. See red.md.
Usage: python -B red.py red.txt
"""

from collections import defaultdict
from itertools import product
from sys import argv

W = [s.bit_count() for s in range(128)]
SUB = [[a for a in range(s) if a & s == a] for s in range(128)]
PRED = [[s ^ (1 << i) for i in range(7) if s & (1 << i)] for s in range(128)]


def check(blocks, strong):
    """Use ordinary multilinear coefficients, without precomputed face codes."""
    fixed = list(map(int, ''.join(blocks)))
    h, f, r, t = ([0] * 128 for _ in range(4))

    def visit(s):
        if s == 128:
            raise ArithmeticError(('Seven doubled singletons', h))
        m = W[s]
        sf = sum(f[j] for j in SUB[s])
        sr = sum(r[j] for j in SUB[s])
        st = sum(t[j] for j in SUB[s]) if strong else 0
        odd = sum(h[j] & 1 for j in PRED[s])
        candidates = [fixed[s]] if s < len(fixed) else range(min(5, m) + 1)
        for x in candidates:
            if x > min(5, m) or (m == 1 and x != 1):
                raise ArithmeticError(('Invalid exponent', s, x))
            y = (x + 4 - 2 * (m - odd if x & 1 else odd)) % 6
            h[s] = x
            f[s] = ((1 << x) - sf) % 63
            r[s] = ((1 << x) - (1 << y) - sr) % 63
            if (m > 4 and f[s]) or (m > 3 and r[s]):
                if s < 64:
                    raise ArithmeticError(('Bad leaf', s, fixed))
                continue
            if strong and s < 64:
                if y > 10 - m:
                    raise ArithmeticError(('Bad mate', s, y))
                t[s] = ((1 << (m - x)) - (1 << (10 - m - y)) - st) % 63
                if m > 5 and t[s]:
                    raise ArithmeticError(('Bad T', s, t[s]))
            if s == 63 and len(fixed) == 64:
                return
            visit(s + 1)

    visit(0)


def graph(words):
    adj = defaultdict(set)
    label = defaultdict(set)
    for s in words:
        root, a, b, c = (s[i:i+16] for i in range(0, 64, 16))
        for i, j in [(a, b), (b, a)]:
            adj[root, i].add(j)
            label[root, i, j].add(c)
    triangles = decorated = 0
    for (root, a), near in adj.items():
        for b in near:
            if b < a:
                continue
            for c in near & adj[root, b]:
                if c < b:
                    continue
                triangles += 1
                for ab, ac, bc in product(label[root, a, b], label[root, a, c],
                                          label[root, b, c]):
                    decorated += 1
                    check([root, a, b, ab, c, ac, bc], False)
    print(len(words), len({s[:16] for s in words}), len(adj), triangles, decorated)


def main(path):
    counts, words, strong = {}, [], []
    with open(path, encoding="ascii") as src:
        for line in src:
            row = line.split()
            if row[0] == 'leaf':
                _, flag, s = row
                if len(s) != 64 or flag not in ('0', '1'):
                    raise ArithmeticError(row)
                check([s], flag == '1')
                words.append(s)
                if flag == '1':
                    strong.append(s)
            else:
                code, vertices, partial, leaves = map(int, row)
                if code in counts:
                    raise ArithmeticError(('Repeated root', code))
                counts[code] = vertices, partial, leaves
    if len(counts) != 6154 or sum(d[2] for d in counts.values()) != len(words):
        raise ArithmeticError('Incomplete enumeration')
    print('anchors vertices pairs partial')
    print(len(counts), sum(d[0] for d in counts.values()),
          sum(d[0] * (d[0] + 1) // 2 for d in counts.values()),
          sum(d[1] for d in counts.values()))
    print('leaves roots vertices triangles decorated')
    graph(strong)
    graph(words)


if __name__ == "__main__":
    main(argv[1])
