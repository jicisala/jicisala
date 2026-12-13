"""Single-red check for sign.md. Run with Python >= 3.10 and NumPy >= 2.0."""
from functools import cache
from itertools import combinations, product
import numpy as np


@cache
def subsets(n, k):
    return sorted(sum(1 << i for i in t) for t in combinations(range(n), k))


def inside(y, sets):
    return sum(1 << i for i, t in enumerate(sets) if t & y == t)


def relabel(n, h):
    """A permutation only. No need to find a canonical labeling."""
    triples = subsets(n, 3)
    edges = {t for j, t in enumerate(triples) if h >> j & 1}
    degree = [sum(t >> i & 1 for t in edges) for i in range(n)]
    signature = [sorted(sorted(degree[j] for j in range(n) if t >> j & 1)
                        for t in edges if t >> i & 1) for i in range(n)]
    p = sorted(range(n), key=lambda i: (degree[i], signature[i]))
    return sum(1 << k for k, t in enumerate(triples)
               if sum(((t >> i) & 1) << p[i] for i in range(n)) in edges)


def extend(n, h):
    """Append vertex n, assigning triples involving it in increasing mask order."""
    triples = subsets(n, 3)
    pairs = subsets(n, 2)
    links = np.array([0], dtype=np.int64)
    for i in range(1, n):
        # Assign the i pairs whose larger endpoint is i.
        extra = np.arange(1 << i, dtype=np.int64) << (i * (i - 1) // 2)
        links = (links[:, None] + extra).ravel()
        # Test Y union {n}, where max(Y)=i. Sizes <=4 pass automatically.
        for k in range(4, i + 2):
            if k % 3 == 0:
                continue
            for z in subsets(i, k - 1):
                y = z | (1 << i)
                count = (h & inside(y, triples)).bit_count()
                forbidden = (2 * (3 - k) - count) % 3
                links = links[np.bitwise_count(links & inside(y, pairs)) % 3 != forbidden]
                if not len(links):
                    return
    for link in links:
        yield h + (int(link) << len(triples))


def kernel(a):
    """Columns span the right nullspace modulo 7."""
    m, n = a.shape
    pivots = []
    for j in range(n):
        i = len(pivots)
        rows = np.flatnonzero(a[i:, j])
        if not len(rows):
            continue
        k = i + rows[0]
        a[[i, k]] = a[[k, i]]
        a[i] = (a[i] * pow(int(a[i, j]), -1, 7)) % 7
        rows = np.flatnonzero(a[:, j])
        rows = rows[rows != i]
        a[rows] = (a[rows] - a[rows, j, None] * a[i]) % 7
        pivots.append(j)
    free = [i for i in range(n) if i not in pivots]
    w = np.zeros((n, len(free)), dtype=np.int32)
    w[pivots] = -a[:len(pivots), free]
    w[free] = np.eye(len(free), dtype=np.int32)
    return w


def projection(n):
    triples = subsets(n, 3)
    y = np.arange(1 << n, dtype=np.int32)
    s = np.bitwise_count(y).astype(np.int32)
    j = y[(s == 3) | (s == 4)]
    # Degree-four interpolation from values on layers three and four.
    a = ((j & y[:, None]) == j) * np.where(s[j] == 3, 4 - s[:, None], 1)
    a = (a % 7).astype(np.int32)
    contained = [inside(int(v), triples) for v in y]

    def accepts(h):
        p = np.array([(h & mask).bit_count() % 3 for mask in contained])
        l = a[:, p[j] != 0]
        w = kernel(l[p == 0])
        if not w.shape[1]:
            return False
        rows = (l[p != 0] @ w) % 7
        if not np.all(np.any(rows, axis=1)):
            return False
        # Normalize so every row must take a value in {1,2,4}.
        delta = (p * np.where(s % 3 == 1, 1, -1)) % 3
        rows[delta[p != 0] == 2] *= -1
        rows %= 7
        leading = rows[np.arange(len(rows)), np.argmax(rows != 0, axis=1)]
        inverse = np.array([0, 1, 4, 5, 2, 3, 6], dtype=np.int32)
        normalized = (rows * inverse[leading, None]) % 7
        classes = {}
        for row, v in zip(normalized, leading):
            tag = int(v) in (1, 2, 4)
            if classes.setdefault(row.tobytes(), tag) != tag:
                return False
        return True

    return accepts


def enumerate_triples():
    cases = {1}  # An active triple on the initial three vertices.
    for n in range(3, 11):
        children = {relabel(n + 1, g) for h in cases for g in extend(n, h)}
        cases = children if n < 7 else set(filter(projection(n + 1), children))
        print(n + 1, len(children), len(cases))
    c = (8, 9, 10)
    blocks = ((0, 1, 2, 7), (3, 4, 5, 6))
    expected = {(1 << i) | (1 << j) | (1 << k)
                for i in c for b in blocks for j, k in combinations(b, 2)}
    survivor = sum(1 << i for i, t in enumerate(subsets(11, 3)) if t in expected)
    if cases != {survivor}:
        raise RuntimeError("unexpected eleven-point survivors")


def final_check():
    positive, negative = (1, 2, 4), (3, 5, 6)
    profiles = {}
    for a in negative:
        for values in product(positive, repeat=4):
            slope = tuple((v - a) % 7 for v in values)
            total = a + sum(slope)
            if total % 7 not in positive or any((total - t) % 7 not in negative for t in slope):
                continue
            if slope in profiles:
                raise RuntimeError("ambiguous slope")
            profiles[slope] = a
    matrices = []
    for first in product(profiles, repeat=3):
        if any(sum(column) % 7 for column in zip(*first)):
            continue
        matrices.append([[(profiles[slope] + slope[i] + slope[j]) % 7
                          for i, j in combinations(range(4), 2)]
                         for slope in first + first[::-1]])
    count = 0
    for m, n in product(matrices, repeat=2):
        if all((m[i][j] + n[j][i]) % 7 in positive for i in range(6) for j in range(6)):
            count += 1
    print("profiles, matrices, joins, survivors", len(profiles), len(matrices),
          len(matrices)**2, count)
    if count:
        raise RuntimeError("surviving join")


if __name__ == "__main__":
    enumerate_triples()
    final_check()
