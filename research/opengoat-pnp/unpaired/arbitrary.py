# Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
"""Finish the (4,b) modular search from arbitrary.cpp output. Python 3.10+."""
from collections import defaultdict
from functools import cache
from pathlib import Path
import sys


def require(ok, note="consistency check"):
    if not ok:
        raise ArithmeticError(note)


def powers(s):
    while s:
        yield s & -s
        s &= s - 1


def before(s):
    t = s
    while t:
        t = (t-1) & s
        yield t


def mobius(h):
    u = list(h)
    for bit in powers(len(u)-1):
        for i in range(len(u)):
            if i & bit:
                u[i] -= u[i-bit]
    return u


def raw(m, x, odd):
    y = (x + 4 - 2*(odd if x % 2 == 0 else m-odd)) % 6
    return (1 << x), ((1 << x) - (1 << y))//3


@cache
def block(row, previous):
    """Raw F and R on a block of 16 red masks."""
    data = []
    for i, x in enumerate(row):
        o = sum(row[i-b] % 2 for b in powers(i)) + sum(v[i] % 2 for v in previous)
        data.append(raw(i.bit_count()+len(previous), x, o))
    return data


@cache
def coeff(t):
    """Direct inversion on the whole face for independent checks and targets."""
    h = sum(t, ())
    require(len(h) & (len(h)-1) == 0)
    f, r = [], []
    for i, x in enumerate(h):
        require(0 <= x <= min(5, i.bit_count()))
        changes = sum((h[i-b]^x) & 1 for b in powers(i))
        y = (x+4-2*changes) % 6
        f.append(2**x)
        r.append((2**x - 2**y)//3)
    f, r = mobius(f), mobius(r)
    require(all(i.bit_count() <= 4 or v % 63 == 0 for i, v in enumerate(f)))
    require(all(i.bit_count() <= 3 or v % 21 == 0 for i, v in enumerate(r)))
    return f, r


W = [i.bit_count() for i in range(16)]
STD = tuple(W)
SPECIAL = tuple(map(int, "0110102312030334"))
SUB = [tuple(before(i)) for i in range(16)]
PRED = [tuple(i-b for b in powers(i)) for i in range(16)]
OPTIONS = {(m, o): tuple((x, *raw(m,x,o)) for x in range(min(5,m)+1))
           for m in range(11) for o in range(m+1)}


def fill(tab):
    """Given all proper blue blocks, try every last block."""
    j = len(tab)
    k = j.bit_count()
    require(j == 2**k - 1)
    prior = [block(row, tuple(tab[i-b] for b in powers(i)))
             for i, row in enumerate(tab)]
    signs = [(-1)**(k-i.bit_count()) for i in range(j)]
    df = [sum(s*p[i][0] for s, p in zip(signs, prior)) for i in range(16)]
    dr = [sum(s*p[i][1] for s, p in zip(signs, prior)) for i in range(16)]
    parity = [sum(tab[j-b][i] & 1 for b in powers(j)) for i in range(16)]
    f, r, h = [0]*16, [0]*16, [0]*16

    def visit(i):
        if i == 16:
            yield tuple(h)
            return
        o = parity[i] + sum(h[t] & 1 for t in PRED[i])
        m = k+W[i]
        a = df[i] - sum(f[t] for t in SUB[i])
        b = dr[i] - sum(r[t] for t in SUB[i])
        for x, F, R in OPTIONS[m,o]:
            if m > 3 and (b+R) % 21:
                continue
            if m > 4 and (a+F) % 63:
                continue
            f[i], r[i], h[i] = a+F, b+R, x
            yield from visit(i+1)
    yield from visit(0)


@cache
def positions(mask):
    """Submasks in increasing order except the mask itself."""
    return tuple(sorted(before(mask)))


def grow(A):
    k = len(next(iter(A))).bit_length()
    choices = defaultdict(set)
    for t in A:
        for j in range(1, len(t)):
            choices[tuple(t[i] for i in positions(j))].add(t[j])

    def rec(t):
        j = len(t)
        if j == 2**k-1:
            for row in fill(t):
                yield t+(row,)
            return
        for row in choices.get(tuple(t[i] for i in positions(j)), ()):
            if j == 2**(k-1) and row < t[j//2]:
                continue
            yield from rec(t+(row,))

    for t in A:
        yield from rec(t)


def need(a):
    h = sum(a, ())
    f, r = coeff(a)
    bits = list(powers(len(h)-1))
    for i in range(len(h)):
        if i.bit_count() == 2:
            yield -2*r[i] - sum(r[i+v] for v in bits if not i & v), 21
        if i.bit_count() == 3:
            yield 3*r[i]-2*f[i] - sum(f[i+v] for v in bits if not i & v), 63
    for i in range(len(h)):
        yield 4 - sum((h[i]^h[i^v]) & 1 for v in bits), 3


def column(a,b):
    h = sum(a+b, ())
    n = len(h)//2
    f,r = coeff(a+b)
    for i in range(n):
        if i.bit_count() == 2:
            yield r[n+i]
        if i.bit_count() == 3:
            yield f[n+i]
    for i in range(n):
        yield (h[i]^h[n+i]) & 1


def spans(rows, target, p):
    basis = {}
    for source in rows+[target]:
        v = [x % p for x in source]
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in basis:
                if source is target:
                    return False
                c = pow(v[j], -1, p)
                basis[j] = [(x*c) % p for x in v]
                break
            c = v[j]
            for i in range(j,len(v)):
                v[i] = (v[i]-c*basis[j][i]) % p
    return True


def possible(a, extensions):
    if not extensions:
        return False
    target, mod = zip(*need(a))
    if all(x % m == 0 for x,m in zip(target,mod)):
        return True
    rows = [tuple(column(a,b)) for b in extensions]
    for p in (3,7):
        ids = [j for j,m in enumerate(mod) if m % p == 0]
        if not spans([[row[j] for j in ids] for row in rows],
                     [target[j] for j in ids],p):
            return False
    return True


def prune(T):
    """Keep all restrictions and require an attainable sum for every extension."""
    changed = True
    while changed:
        changed = False
        for k in reversed(range(len(T)-1)):
            extensions = defaultdict(set)
            removed = set()
            for t in T[k+1]:
                for bit in powers(len(t)-1):
                    a = tuple(row for i,row in enumerate(t) if not i & bit)
                    if a not in T[k]:
                        removed.add(t)
                        break
                    b = tuple(row for i,row in enumerate(t) if i & bit)
                    extensions[a].add(b)
            T[k+1] -= removed
            lost = {a for a in T[k] if not possible(a,extensions[a])}
            T[k] -= lost
            if removed or lost:
                changed = True

def load(path):
    verts, live = defaultdict(set), defaultdict(list)
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        w = line.split()
        if not w:
            continue
        if w[0] == 'case':
            case = w[1]
        if w[0] == 'v':
            a,v = tuple(map(int,w[1])),tuple(map(int,w[2]))
            require(len(a)==len(v)==16 and len(w)==4)
            live[case].append((a,v))
            if case=='four':
                coeff((a,v))
                verts[a].add(v)
    normal = tuple(i%2 for i in range(16))
    require(live["good"] == [(normal,normal)] and not live["even"])
    require(len(verts)==12 and sum(map(len,verts.values()))==187)
    return verts


def odd_pairs(t):
    return {i for i,row in enumerate(t) if i.bit_count()==2 and row[3]%2}


def additional_checks(T):
    """Only needed for the one exceptional nonstandard red table."""
    for k in (5,6):
        T.append(set(grow(T[-1])))
        for t in T[k]:
            coeff(t)
    for k in (4,5,6):
        with_four = 0
        for t in T[k]:
            E = odd_pairs(t)
            active = {b for pair in E for b in powers(pair)}
            if len(active)<4:
                continue
            require(len(active)==4 and len(E)==6)
            with_four += 1
            for b in powers(len(t)-1):
                if b not in active:
                    require(all(t[j] == t[j^b] for j in range(len(t))))
            if k==4:
                h = sum(t, ())
                g = mobius([2**(j.bit_count()-x) for j,x in enumerate(h)])
                require(g[31]==12)
        print("clique check",k,len(T[k]),with_four)
        require(with_four == {4:1,5:3,6:6}[k])


def run(path):
    vertices = load(path)
    for a,labels in sorted(vertices.items()):
        T = [{(a,)}, {(a,v) for v in labels}]
        for k in (2,3,4):
            T.append(set(grow(T[-1])))
            for t in T[k]:
                coeff(t)
        counts = [len(x) for x in T[1:]]
        prune(T)
        print(''.join(map(str,a)),*counts,"->",*(len(x) for x in T[1:]),flush=True)
        for k,tables in enumerate(T):
            for t in tables:
                for i,x in enumerate(t[-1]):
                    if a==STD and W[i]+k<=3:
                        require(x==W[i])
                    if a==SPECIAL and W[i]<=1 and W[i]+k<=4:
                        require(x==W[i])
                    if a!=STD and W[i]+k<=4:
                        if a==SPECIAL and k==2 and W[i]==2:
                            require(x%2 == t[-1][3]%2)
                        else:
                            require(x%2 == W[i]%2)
        if a==SPECIAL:
            additional_checks(T)
        coeff.cache_clear()
        block.cache_clear()
    print("All checks passed.")


if __name__=="__main__":
    run(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_suffix(".txt"))
