"""Quintic tables on ten bits, with exact pairs and parity on triples.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex. See star55.md.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations


def lists(size, largest):
    return combinations_with_replacement(range(largest+1), size)


def mate(size, exponent, odd):
    r = size-odd if exponent % 2 else odd
    return (exponent+5-2*r) % 6


def quartet_sums(i, values):
    """Sum the F, G, P, Q discrepancies on four-sets with i reds."""
    f = g = p = q = 0
    for x in values:
        r = i if x % 2 == i else 4-i  # i is zero or one
        y = (x+5-2*r) % 6
        f += 2**x-2**i
        g += 2**(4-x)-2**(4-i)
        p += 2**x+2**y-2**i-2**(5-i)
        q += 2**(4-x)+2**(6-y)-2**(4-i)-2**(1+i)
    return f, g, p, q


def quintets(base, p, q, odd):
    for x in range(6):
        y = mate(5, x, odd)
        if ((base+p-2**x-2**y) % 63 == 0 and
                (base+q-2**(5-x)-2**(5-y)) % 63 == 0):
            yield x


def six_sets():
    """Group possible five-set values by the four target sums at size six."""
    ans = defaultdict(list)
    for a in lists(5, 5):
        for b in range(6):
            f5 = sum(2**v-2 for v in a)+2**b-1
            g5 = sum(2**(5-v)-16 for v in a)+2**(5-b)-32
            odd = sum(v % 2 for v in a)+b % 2
            for x in range(6):
                y = mate(6, x, odd)
                if y > 4 or mate(4, y, 4) != x:
                    continue
                key = ((2**x-f5) % 63, (2**(6-x)-g5) % 63,
                       (2**x+2**y) % 63, (2**(6-x)+2**(4-y)) % 63, b)
                ans[key].append(a)
    return ans


def candidates():
    options = six_sets()
    for u in lists(5, 4):
        f, g, p, q = quartet_sums(0, u)
        for b in quintets(33, p, q, sum(v % 2 for v in u)):
            for w in lists(10, 4):
                ff, gg, pp, qq = quartet_sums(1, w)
                for m in range(11):
                    key = ((2-f-ff+6*m) % 63, (32-g-gg-3*m) % 63,
                           (18+p+pp+18*m) % 63, (33+q+qq+18*m) % 63, b)
                    for a in options[key]:
                        yield u, b, w, m, a


def local_lists():
    ans = defaultdict(list)
    for x in range(5):
        _, _, p, q = quartet_sums(0, [x])
        for row in lists(4, 4):
            _, _, pp, qq = quartet_sums(1, row)
            odd = x % 2 + sum(v % 2 for v in row)
            for d in range(7):
                for a in quintets(18, p+pp+9*d, q+qq+9*d, odd):
                    ans[x, a].append((row, d))
    return ans


# Exact degree vectors of all simple graphs on five labeled vertices.
EDGES = list(combinations(range(5), 2))
DEGREES = {tuple(sum((mask >> j) & 1 for j, e in enumerate(EDGES) if i in e)
                 for i in range(5)) for mask in range(1024)}


def realizable(rows):
    """Can the five rows be the incident colors of an edge coloring of K5?"""
    left = [[row.count(v) for v in range(5)] for row in rows]

    def walk(k):
        if k == 10:
            return True
        i, j = EDGES[k]
        for v in range(5):
            if left[i][v] and left[j][v]:
                left[i][v] -= 1
                left[j][v] -= 1
                if walk(k+1):
                    return True
                left[i][v] += 1
                left[j][v] += 1
        return False

    return walk(0)


def compatible(u, w, m, a, options):
    left = [2*w.count(v) for v in range(5)]
    rows, degrees = [], []

    def visit(i, total):
        if i == 5:
            return total == 0 and tuple(degrees) in DEGREES and realizable(rows)
        for row, d in options[u[i], a[i]]:
            if d > total or total-d > (4-i)*min(m, 6) or not 0 <= m-d <= 4:
                continue
            if any(left[v] < row.count(v) for v in row):
                continue
            for v in row:
                left[v] -= 1
            rows.append(row)
            degrees.append(m-d)
            if visit(i+1, total-d):
                return True
            rows.pop()
            degrees.pop()
            for v in row:
                left[v] += 1
        return False

    return visit(0, 3*m)


def main():
    options = local_lists()
    tested = surviving = 0
    for u, b, w, m, a in candidates():
        tested += 1
        for order in set(permutations(a)):
            if any(u[j] == u[j+1] and order[j] > order[j+1] for j in range(4)):
                continue
            if compatible(u, w, m, order, options):
                surviving += 1
                if (u, b, w, m, order) != ((0,)*5, 0, (1,)*10, 0, (1,)*5):
                    raise ArithmeticError((u, b, w, m, order))
    print(tested, surviving)
    if (tested, surviving) != (1639, 1):
        raise ArithmeticError("unexpected counts")


if __name__ == "__main__":
    main()
