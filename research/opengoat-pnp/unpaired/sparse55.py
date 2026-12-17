"""Six-point tests on the records printed by sparse55.cpp.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys

from star55 import lists, mate, quartet_sums, quintets, six_sets


def read(line):
    raw = line.split()
    k = int(raw[0])
    blue_graph = int(raw[3])
    missing = list(map(int, raw[4:9]))
    bad = {int(t.strip("()")) for t in raw[9:9+k]}
    wrong = list(map(int, raw[-3]))
    raised = list(map(int, raw[-1]))
    if len(bad) != k or len(raised) != 10 or len(wrong) != 10:
        raise ArithmeticError("invalid record")
    return blue_graph, missing, bad, wrong, raised


BLUE = tuple(range(5, 10))
SIX = six_sets()
MIXED = [(w, quartet_sums(1, w)) for w in lists(10, 4)]


def profile(line):
    graph, missing, bad, wrong, raised = read(line)
    edges = {e for j, e in enumerate(combinations(BLUE, 2)) if graph >> j & 1}
    edges.update((i, j) for i in range(5) for j in BLUE
                 if not (missing[i] >> (j-5) & 1))
    # Only pure blue triples and triples with one red are needed.
    def triple(t):
        i = int(t[0] < 5)
        x = i ^ 2 if sum(1 << v for v in t) in bad else i
        y = mate(3, x, sum(pair in edges for pair in combinations(t, 2)))
        f = 2**x-2**i
        g = 2**(3-x)-2**(3-i)
        return f, g, f+2**y-2**(5-i), g+2**(7-y)-2**(2+i)

    def sums(points):
        return tuple(map(sum, zip(*(triple(t) for t in combinations(points, 3)))))

    count = sum(wrong[5:])//2
    e = len([a for a in edges if a[0] >= 5])
    _, _, p, q = sums(BLUE)
    choices = []
    for u in lists(5, 4):
        _, _, pp, qq = quartet_sums(0, u)
        for b in quintets(33, pp-p-27*count, qq-q-9*count, sum(v % 2 for v in u)):
            choices.extend((w, b) for w in sorted(set(permutations(u))))

    stars = []
    for red in range(5):
        c, z = missing[red].bit_count(), raised[red]
        f2 = e+3*(count-e)-c+3*z
        g2 = -2*e-3*(count-e)+2*c-3*z
        p2, q2 = -27*count-9*c+27*z, -9*count+18*c-27*z
        points = (red,)+BLUE
        f, g, p, q = sums(points)
        change = (f-f2, g-g2, 3*p2-2*p, 3*q2-2*q)

        shifts = []
        for i in BLUE:
            _, _, p, q = sums(tuple(v for v in points if v != i))
            c0 = c-int((red, i) not in edges)
            n = count-wrong[i]
            # Allow every possible exponent on the omitted mixed pair.
            values = []
            for z0 in range(c0+1):
                if 0 <= z-z0 <= c-c0:
                    values.append(((-27*n-9*c0+27*z0-p) % 63,
                                   (-9*n+18*c0-27*z0-q) % 63))
            shifts.append(tuple(values))
        stars.append((change, tuple(shifts)))
    return choices, stars


@cache
def aggregates(u, b, change):
    f, g, p, q = quartet_sums(0, u)
    df, dg, dp, dq = change
    ans = []
    for w, (ff, gg, pp, qq) in MIXED:
        key = ((2-f-ff+df) % 63, (32-g-gg+dg) % 63,
               (18+p+pp+dp) % 63, (33+q+qq+dq) % 63, b)
        for a in SIX.get(key, ()):
            ans.append((a, w))
    return ans


@cache
def local(x, shifts):
    _, _, p, q = quartet_sums(0, [x])
    ans = []
    for row in lists(4, 4):
        _, _, pp, qq = quartet_sums(1, row)
        for dp, dq in shifts:
            for a in quintets(18, p+pp+dp, q+qq+dq,
                              x % 2+sum(v % 2 for v in row)):
                ans.append((a, row))
    return ans


def fits(u, b, change, shifts):
    for a, w in aggregates(tuple(sorted(u)), b, change):
        unused = Counter(a)
        left = Counter(w+w)

        def visit(i):
            if i == 5:
                return True
            for val, row in local(u[i], shifts[i]):
                if not unused[val] or not Counter(row) <= left:
                    continue
                unused[val] -= 1
                left.subtract(row)
                if visit(i+1):
                    return True
                left.update(row)
                unused[val] += 1
            return False

        if visit(0):
            return True
    return False


def main(files):
    lines = []
    counts = [[0]*7 for _ in range(6)]
    graphs = 0
    for name in files:
        data = Path(name).read_bytes()
        enc = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        for line in data.decode(enc).splitlines():
            if " parity " in line:
                lines.append(line)
            elif line.startswith("graphs "):
                graphs += int(line.split()[1])
            else:
                j, *row = map(int, line.split())
                if len(row) != 7 or not 1 <= j <= 6:
                    raise ArithmeticError("invalid count row")
                for col, n in enumerate(row):
                    counts[j-1][col] += n
    print("graphs", graphs)
    for j, row in enumerate(counts):
        print(j+1, *row)
    if graphs != 32534 or [r[-1] for r in counts] != [0, 0, 0, 0, 3, 1]:
        raise ArithmeticError("unexpected counts")
    if len(lines) != 4:
        raise ArithmeticError("unexpected number of residual records")
    for line in sorted(lines):
        choices, stars = profile(line)
        history = [len(choices)]
        for change, shifts in stars:
            choices = [(u, b) for u, b in choices if fits(u, b, change, shifts)]
            history.append(len(choices))
        print(line.split()[0], history)
        if choices:
            raise ArithmeticError("unresolved record")


if __name__ == "__main__":
    main(sys.argv[1:])
