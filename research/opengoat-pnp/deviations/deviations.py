"""Reconstruct and check the ten-coordinate scalar search with integer arithmetic.

Run this beside scalar5.cpp and rays144.json, with the compiled program as
the single argument. The adjacent frontier directory supplies the earlier
graph generator and population certificates.
"""
from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parent / "frontier"
sys.path.insert(0, str(FRONTIER))
from balanced import graphs, check, dot, system

MASKS = [[s for s in range(1024) if s.bit_count() == k] for k in range(11)]
EXCEPTION = (930, 961, 384, 640, 992, 17, 18, 31, 535, 283)
STANDARD = (992,) * 5 + (31,) * 5


def renumber(g, order):
    return tuple(sum(((g[i] >> j) & 1) << k for k, j in enumerate(order))
                 for i in order)


def canonical(g):
    """Preserve the two colors while reducing repeated adjacency lists."""
    colors = [0]*5 + [1]*5
    while True:
        signatures = [(colors[i], tuple(sorted(colors[j] for j in range(10)
                                                if g[i] >> j & 1)))
                      for i in range(10)]
        ids = {s: j for j, s in enumerate(sorted(set(signatures)))}
        refined = [ids[s] for s in signatures]
        if refined == colors:
            break
        colors = refined
    groups = [tuple(i for i in range(10) if colors[i] == j)
              for j in range(max(colors)+1)]
    return min(renumber(g, sum(parts, ()))
               for parts in product(*(permutations(block) for block in groups)))


def input_graphs():
    data = json.loads((FRONTIER / "balanced.json").read_text())
    states, columns, rhs = system(5)
    tests = []
    for w in data[1]:
        check(all(type(x) is int for x in w))
        tests.append((w[len(rhs):], 512 * min(dot(w, col) for col in columns)
                      - dot(w[:len(rhs)], rhs)))
    pairs = list(combinations(range(10), 2))
    triples = list(combinations(range(10), 3))
    colors = []
    for red in combinations(range(10), 5):
        if 0 not in red:
            continue
        def blocks(sets):
            return [sum(1 << k for k, s in enumerate(sets)
                        if sum(i in red for i in s) == a)
                    for a in range(len(sets[0])+1)]

        colors.append((red + tuple(i for i in range(10) if i not in red),
                       blocks(pairs), blocks(triples)))
    raw = set()
    keep = {}
    for g in graphs():
        edges = sum(1 << j for j, (a, b) in enumerate(pairs) if g[b] >> a & 1)
        one, two = 0, 0
        for j, (a, b, c) in enumerate(triples):
            z = (g[b] >> a & 1) + (g[c] >> a & 1) + (g[c] >> b & 1)
            if z == 1:
                one |= 1 << j
            if z == 2:
                two |= 1 << j
        for order, ep, tp in colors:
            profile = tuple((u & edges).bit_count() for u in ep)
            profile += tuple((u & v).bit_count() for u in tp for v in (one, two))
            if profile not in keep:
                keep[profile] = all(dot(w, profile) >= limit for w, limit in tests)
            if keep[profile]:
                adj = tuple(g[i] + sum(1 << j for j in range(i+1, 10)
                                       if g[j] >> i & 1) for i in range(10))
                raw.add(renumber(adj, order))
    check(len(keep) == 18321 and sum(keep.values()) == 391)
    oriented = {canonical(g) for g in raw}
    swap = tuple(range(5, 10)) + tuple(range(5))
    result = sorted({min(g, canonical(renumber(g, swap))) for g in oriented})
    check((len(raw), len(oriented), len(result)) == (5891, 639, 381))
    check(result[375] == EXCEPTION and result[378] == STANDARD)
    return result


def automorphisms(g, prefix=()):
    i = len(prefix)
    if i == 10:
        yield prefix
        return
    for j in range(10):
        if j in prefix:
            continue
        if i and ((j < 5) == (prefix[0] < 5)) != (i < 5):
            continue
        if all(((g[j] >> p) & 1) == ((g[i] >> k) & 1)
               for k, p in enumerate(prefix)):
            yield from automorphisms(g, prefix + (j,))


def edges(g, s):
    return sum((g[i] & s).bit_count() for i in range(10) if s >> i & 1) // 2


def outer_values(g, z):
    values = {0: 2, 1023: 64}
    for s in MASKS[1]:
        values[s], values[1023 ^ s] = 3, 48
    for s in MASKS[2]:
        odd = edges(g, s)
        r = 15 if not odd else 12 if (s & 31).bit_count() == 1 else 24
        values[s] = 5 - odd
        values[1023 ^ s] = 3*r - values[s]
    for s, w in zip(MASKS[3], z):
        o = edges(g, s) % 3
        r = (15, 11, 10)[o] + 3*w
        values[s] = 9 if bool(w) == (o == 2) else 6
        values[1023 ^ s] = 3*r - values[s]
    return values


def check_last(g, candidates):
    # The automorphism acts on the scalar data even if it exchanges colors.
    def transform(p, z):
        by_mask = dict(zip(MASKS[3], z))
        return tuple(by_mask[sum(1 << p[i] for i in range(10) if s >> i & 1)]
                     for s in MASKS[3])

    autos = list(automorphisms(g))
    reps = {min(transform(p, z) for p in autos) for z in candidates}
    check(len(reps) == 1)
    rays = json.loads((HERE / "rays144.json").read_text())
    check(len(rays) == 1 and all(type(x) is int for x in rays[0]))
    c = [0]*1024
    ids = [s for s in range(1024) if s.bit_count() > 5]
    check(len(ids) == len(rays[0]))
    for i, w in zip(ids, rays[0]):
        for s in range(1024):
            c[s] += (-1)**((i & s).bit_count()) * w
    values = outer_values(g, reps.pop())
    floor = sum(c[s]*v for s, v in values.items())
    for s in MASKS[4]:
        floor += min(c[s]*p + c[1023 ^ s]*q for p, q in
                     [(8, 16), (10, 20), (17, 16), (8, 34), (17, 34), (10, 65)])
    for s in MASKS[5]:
        floor += min(12*c[s], 33*c[s])
    check(floor == 611522856)
    print("Walsh lower bound", floor)


def exceptional_constraints():
    g = EXCEPTION
    o = {t: edges(g, t) % 3 for t in MASKS[3]}
    check(Counter(o.values()) == {0: 32, 1: 42, 2: 46})
    base = {t: (15, 11, 10)[o[t]] for t in MASKS[3]}
    p = {s: 5 - edges(g, s) for s in MASKS[2]}
    r = {s: 15 if p[s] == 5 else 12 if (s & 31).bit_count() == 1 else 24
         for s in MASKS[2]}
    total = sum(r.values())
    l = (4*sum(p.values()) + 3*total - 2540) // 3
    b = [4*sum(r[s] for s in r if s & i) + total - 690
         - sum(base[t] for t in base if t & i) for i in MASKS[1]]
    check(l == 70 and b == [63, 63, 33, 33, 33, 33, 33, 33, 63, 63])
    b = [u//3 for u in b]
    w = sum(b)//3
    check(w == 50)
    # A reversal adds 30 to total R on pairs and hence 60 to W.
    check(5*(l+30+46-120) > w+60)
    minima = [10**6]*3
    for t in MASKS[3]:
        a = 3*base[t] + sum(base[u] for u in base if not u & t)
        a += 3*(w-sum(b[i] for i in range(10) if t >> i & 1))
        a += 494-3*sum(r[s] for s in r if not s & t)
        minima[o[t]] = min(minima[o[t]], a)
    check(minima == [36, 22, 14])
    check(minima[0]+150 > 159 and minima[2]+180 > 167)
    possibilities = [(x, y, z) for z in range(47) for y in range(43)
                     for x in [120-46-l+z-y]
                     if 0 <= x <= 32 and 3*x+y+5*z == w]
    check(possibilities == [(8, 1, 5), (5, 5, 6), (2, 9, 7)])
    print("Exceptional graph count triples", possibilities)


def main():
    check(len(sys.argv) == 2)
    graph_list = input_graphs()
    print("Graph representatives", len(graph_list), flush=True)
    text = "".join(" ".join(map(str, g)) + "\n" for g in graph_list)
    exe = Path(sys.argv[1]).resolve()
    output = subprocess.run([str(exe)], input=text, text=True, stdout=subprocess.PIPE,
                            check=True).stdout
    finished = set()
    tables = {144: [], 378: []}
    totals = [0]*4
    for line in output.splitlines():
        tag, number, *rest = line.split()
        i = int(number)
        if tag == "case":
            check(i not in finished and len(rest) == 4)
            finished.add(i)
            counts = tuple(map(int, rest))
            check(counts[3] == len(tables.get(i, [])))
            for j, value in enumerate(counts):
                totals[j] += value
        else:
            check(tag == "witness" and i in tables and i not in finished)
            check(len(rest) == 2 and rest[0] == "-1" and len(rest[1]) == 120)
            tables[i].append(tuple(int(x, 16) for x in rest[1]))
    check(finished == set(range(381)) - {375})
    check(len(tables[144]) == 8 and tables[378] == [(0,)*120])
    print("Plans, search nodes, leaves, survivors", *totals)
    check_last(graph_list[144], tables[144])
    exceptional_constraints()
    print("Remaining nonstandard adjacency masks", EXCEPTION)


if __name__ == "__main__":
    main()
