"""Verify the population certificates for degree caps (4,6) on ten bits.
Python >=3.10, standard library only. See quartic.md for definitions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import prod, comb
from pathlib import Path
import json
import sys


def check(condition):
    if not condition:
        raise ValueError("Certificate check failed")


def parts(P):
    return product(*(range(v + 1) for v in P))


def choose(S, L):
    return prod(comb(s, t) for s, t in zip(S, L))


def measurements(k, x, y):
    f, fc = 2**x, 2**y
    g, gc = 2**(k - x), 2**(10 - k - y)
    r = f - fc
    return f, g, f*f, f*fc, r*r, r*f, r*(g - gc)


def graphs(p):
    # Vertex colors are fixed, degrees increasing within each color.
    masks = [0] * 10

    def visit(i):
        if i == 10:
            yield tuple(masks)
            return
        need = degrees[i] - masks[i].bit_count()
        if need < 0 or need > 9-i:
            return
        blocks = []
        a = i+1
        while a < 10:
            b = a+1
            while b < 10 and degrees[a] == degrees[b] and masks[a] == masks[b]:
                b += 1
            left = degrees[a] - masks[a].bit_count()
            if left < 0 or left > 9-i:
                return
            if left:
                blocks.append((a, b))
            a = b

        def select(j, count):
            if not count:
                yield from visit(i+1)
                return
            if j == len(blocks):
                return
            a, b = blocks[j]
            bound = min(b-a, count)
            for size in range(bound+1):
                if size:
                    masks[a+size-1] |= 1 << i
                yield from select(j+1, count-size)
            for k in range(bound):
                masks[a+k] ^= 1 << i

        yield from select(0, need)

    for red in combinations_with_replacement((0, 3, 6, 9), p):
        for blue in combinations_with_replacement((1, 4, 7), 10-p):
            degrees = red + blue
            if sum(degrees) % 2 == 0:
                yield from visit(0)


def matrix(P, red, allowed=lambda s,x,y: True, profile=False):
    # Keep row order independent of additional restrictions on states.
    states, totals, values = [], {}, []
    for S in parts(P):
        T = tuple(p-s for p,s in zip(P,S))
        k = sum(S)
        if (k,S) > (10-k,T):
            continue
        i = sum(s*t for s,t in zip(S,red))
        totals[S] = choose(P,S) // (2 if S==T else 1)
        for x in range(k+1):
            if k <= 1 and x != i:
                continue
            for y in range(min(6,10-k)+1):
                if (x+y)%2 or (S==T and x>y):
                    continue
                flips = k-i if k==2 and x%2 else i
                if k<=2 and (y-x-4+2*flips)%6:
                    continue
                values.append((S,x,y))
                states.append((S,T,measurements(k,x,y),
                               measurements(10-k,y,x),(-1)**k))
    rows, rhs = [], []

    def add(row, value=0):
        if any(row) or value:
            rows.append(row)
            rhs.append(value)

    for U, value in totals.items():
        add([int(U == s[0]) for s in states], value)
    for L in parts(P):
        if sum(L) >= 6:
            continue
        factors = [(sign * choose(S, L), sign * choose(T, L))
                   for S, T, *_rest, sign in states]
        for j, cap in enumerate((4, 6, 8, 8, 6, 7, 8)):
            if sum(L) + cap < 10:
                add([u * a[j] + v * b[j]
                     for (u, v), (_, _, a, b, _) in zip(factors, states)])

    if profile:
        for k in (2,3):
            for U in parts(P):
                if sum(U)!=k:
                    continue
                for j in range(1,k):
                    rows.append([int(S==U and
                                     (x==1 if k==2 else odd_count(x,y)==j))
                                 for S,x,y in values])
    keep = [i for i,v in enumerate(values) if allowed(*v)]
    return [values[i] for i in keep], [[r[i] for i in keep] for r in rows], rhs


def odd_count(x,y):
    # Count of odd predecessor pairs at a triple, modulo three.
    return ((x+4-y)//2 * (-1)**x) % 3


def dot(u,v):
    check(len(u)==len(v))
    return sum(x*y for x,y in zip(u,v))


def upper(M,b,c,w):
    check(len(w)==len(M) and all(type(v) is int for v in w))
    loss = min(dot(w,col)-10**8*cost for col,cost in zip(zip(*M),c))
    return dot(w,b)-512*loss


def excluded(M,b,w):
    check(len(w)==len(M) and all(type(v) is int for v in w))
    return dot(w,b) < 512*min(dot(w,col) for col in zip(*M))


def bounds(data):
    for p,limit in [(10,16),(7,33),(4,30),(1,13)]:
        V,M,b = matrix((p,10-p),(1,0))
        if p==1:
            for (x,y),limit in zip([(1,1),(2,0),(2,6)],(13,6,3)):
                c = [int(v==((0,2),x,y)) for v in V]
                z = upper(M,b,c,data['blue'][str(y)])
                check(z<limit*10**8)
                print('Blue bound',x,y,z,'/ 100000000')
        else:
            c = [(2**y-2**x)//3 if S==(2,0) else 0 for S,x,y in V]
            z = upper(M,b,c,data['red'][str(p)])
            check(z<limit*10**8)
            print('Red bound',p,z,'/ 100000000')


def mixed_tests():
    # All red-blue pairs have odd exponent. AA pairs are even.
    for j,state in enumerate([(0,6),(0,0)]):
        def ok(s,x,y):
            k,i = sum(s),sum(s[:2])
            if s==(2,0,0) and (x,y)!=state:
                return False
            if k==2 and i and (x%2!=i%2 or (j and i==2 and y==6)):
                return False
            if k==3 and i>=2:
                if odd_count(x,y)!=i*(3-i)%3:
                    return False
                if j and 2**x-2**y!=2**i-2**(4-i):
                    return False
            return True
        yield matrix((2,2,6),(1,1,0),ok)
    # K4 and two isolates in blue.
    def clique(s,x,y):
        k,i = sum(s),s[0]
        if k==2:
            return x%2==int(i==1 or s[1]==2)
        if k==3:
            return odd_count(x,y)==(i*(3-i)+comb(s[1],2))%3
        return True
    yield matrix((4,4,2),(1,0,0),clique)
    # Two possible cubic graphs on six blue vertices.
    def fixed(s,x,y):
        i = s[0]
        return not ((s==(2,0) and y==6) or
                    (sum(s)==3 and i>=2 and 2**x-2**y!=2**i-2**(4-i)))
    V,M,b = matrix((4,6),(1,0),fixed,True)
    for j in (0,6):
        yield V,M,b+[9,24,0,j,18-j,0,24,0,36,0,0]
    # Empty graph in blue. Mark one nonstandard blue pair.
    for state in ((2,0),(2,6)):
        def ok(s,x,y):
            k,i = sum(s),s[0]
            if s==(0,2,0) and (x,y)!=state:
                return False
            if k==2 and (x%2!=i%2 or (i==2 and y==6)):
                return False
            if k==3:
                if odd_count(x,y)!=i*(3-i)%3:
                    return False
                if i>=2 and 2**x-2**y!=2**i-2**(4-i):
                    return False
            return True
        yield matrix((4,2,4),(1,0,0),ok)


def blue_cases(cuts):
    V,M,b = matrix((1,9),(1,0),profile=True)
    keys = [v for v in V if sum(v[0])==2]
    check(keys==[((0,2),x,y) for x,y in ((0,4),(1,1),(2,0),(2,6))]
               +[((1,1),x,y) for x,y in ((0,2),(1,3),(2,4))])
    M.extend([int(v==k) for v in V] for k in keys)
    for w in cuts:
        check(len(w)==len(M) and all(type(t) is int for t in w))
    limits = [512*min(dot(w,col) for col in zip(*M)) for w in cuts]
    triples = list(combinations(range(10),3))
    cache = {}
    cases = []
    total = 0
    for a in graphs(1):
        total += 1
        t = sum(v&1 for v in a)
        e = sum(v.bit_count() for v in a)-t
        if e>12:
            continue
        profile = [e,t,0,0,0,0]
        for i,j,k in triples:
            u = ((a[j]>>i)&1)+((a[k]>>i)&1)+((a[k]>>j)&1)
            if u in (1,2):
                profile[1+2*int(i==0)+u] += 1
        key = tuple(profile)
        if key not in cache:
            cache[key] = []
            for d,f,g in product(range(6),range(3),range(10-t)):
                if 5*e+6*d-15*f!=3+g+2*t+4*(9-t-g):
                    continue
                z = b+profile+[36-e-d-f,e,d,f,g,t,9-t-g]
                if all(dot(w,z)>=l for w,l in zip(cuts,limits)):
                    cache[key].append((d,f,g))
        mask = sum(v << (i*(i-1)//2) for i,v in enumerate(a))
        cases.extend((mask,*row) for row in cache[key])
    print('Generated',total,'graphs;',sum(map(len,cache.values())),
          'surviving profiles;',len(cases),'weighted cases')
    check(total==17221 and len(cases)==337)
    return cases


if __name__=='__main__':
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    bounds(data)
    tests = list(mixed_tests())
    check(len(tests)==len(data['mixed'])==7)
    for (_,M,b),w in zip(tests,data['mixed']):
        check(excluded(M,b,w))
    print('Verified the seven mixed-pair tests')
    out = blue_cases(data['cuts'])
    dest = Path(sys.argv[1] if len(sys.argv)>1 else 'p1case.txt')
    dest.write_bytes(''.join('%d %d %d %d\n'%r for r in out).encode('ascii'))
