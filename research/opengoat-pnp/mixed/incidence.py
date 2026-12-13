"""Exact incidence checks for the balanced twelve-cube. Requires twelve.py."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from math import comb, prod
from pathlib import Path
from twelve import system, SCALE

MASS = 2048 + 66 + 220 + 495


def require(test):
    if not test:
        raise ValueError("Incidence verification failed")


def grid(P):
    return product(*(range(n+1) for n in P))


def red(s):
    return s[0]+s[2]


def erase(s, j):
    return tuple(x-int(i == j) for i,x in enumerate(s))


def pairs(B, i, j):
    if i == j:
        return comb(B[i], 2)
    return B[i]*B[j]


def incidence(h):
    """The original state counts followed by pair, triple and four-set counts."""
    P = h,0,6-h,6
    M, b, V = system(6,6,L=2,mark=(h,0),prefix=2,labels=True)
    keep = []
    for i,(s,x,y) in enumerate(V):
        r = red(s)
        if sum(s) != 3 or (x,y) in ((r,6-r),(3-r,3+r)):
            keep.append(i)
    V = [V[i] for i in keep]
    labels = []
    extra = defaultdict(Counter)
    rhs = Counter()
    for i,(s,x,y) in enumerate(V):
        if sum(s) == 4:
            d = (x+6-y)//2
            o = (4-d if x%2 else d) % 3
            extra['four',s,o,x%2][i] -= 1
        elif sum(s) == 3:
            flip = int(x != red(s))
            for g in range(4):
                if s[g]:
                    extra['triples',erase(s,g),g][i] -= s[g]*flip
                if s[g] < P[g]:
                    extra['up',s,g,flip][i] -= P[g]-s[g]
            extra['triple total',s,flip][i] -= 1

    for s in grid(P):
        k,r = sum(s),red(s)
        if k == 2:
            A = tuple(a-b for a,b in zip(P,s))
            rhs['pair total',s] = prod(comb(p,t) for p,t in zip(P,s))
            for B in grid(A):
                if (sum(B)-2*red(B)) % 3:
                    continue
                i = len(V)+len(labels)
                labels.append(('pair',s,B))
                extra['pair total',s][i] += 1
                for g in range(4):
                    if not A[g]:
                        continue
                    extra['triples',s,g][i] += B[g]
                    for j in range(g+1):
                        if A[j] > (j==g):
                            extra['both',s,g,j][i] -= pairs(B,g,j)
        if k == 3:
            d = 3-r if r%2 else r
            for flip in (0,1):
                for ell in range((-d)%3,10,3):
                    i = len(V)+len(labels)
                    labels.append(('triple',s,flip,ell))
                    extra['triple total',s,flip][i] += 1
                    extra['odd',s,flip][i] -= ell
        if k == 4:
            for W in grid(s):
                o = (4-r if r%2 else r) + (-1)**r*(sum(W)-2*red(W))
                for odd in (0,1):
                    i = len(V)+len(labels)
                    labels.append(('four',s,W,odd))
                    extra['four',s,o%3,odd][i] += 1
                    for g in range(4):
                        if not s[g]:
                            continue
                        t = erase(s,g)
                        for flip in (0,1):
                            count = W[g] if flip else s[g]-W[g]
                            extra['up',t,g,flip][i] += count
                            if odd:
                                extra['odd',t,flip][i] += count
                        for j in range(g+1):
                            if s[j] > (j==g):
                                extra['both',erase(t,j),g,j][i] += pairs(W,g,j)

    rows = [[row[j] for j in keep]+[0]*len(labels) for row in M]
    for key, sparse in extra.items():
        row = [0]*(len(V)+len(labels))
        for i,v in sparse.items():
            row[i] = v
        rows.append(row)
        b.append(rhs[key])

    counts = [[int(sum(s)==3 and x!=r and red(s)==r) for s,x,y in V]
              +[0]*len(labels) for r in range(4)]
    return rows, b, V, labels, counts


def dot(u, v):
    return sum(a*b for a,b in zip(u,v,strict=True))


def upper(M, b, cost, w, mass=MASS):
    require(len(M)==len(w) and all(type(v) is int for v in w))
    floor = min(dot(w,col)-SCALE*c for col,c in zip(zip(*M),cost,strict=True))
    return dot(w,b)-mass*floor


def main_bounds(data):
    M,b,_,_,O = incidence(0)
    require(len(data['main'])==3)
    tests = [((1,0,0,-1),6), ((1,0,0,1),10), ((21,2,2,21),225)]
    for w,(coeff,limit) in zip(data['main'],tests):
        cost = [dot(coeff,t) for t in zip(*O)]
        value = upper(M,b,cost,w)
        print('bound',coeff,value,'/',SCALE)
        require(value < SCALE*limit)

    M,b,V,L,O = incidence(2)
    mark = [0]*len(V)+[int(t[0]=='pair' and t[1]==(2,0,0,0)
                            and t[2][3]==6) for t in L]
    value = upper(M+[O[0],O[3],mark],b+[0,0,1],O[1],data['full'])
    print('full marked pair',value,'/',SCALE)
    require(value < SCALE*54)


def exclusions(data):
    M,b,V,L,O = incidence(3)
    M.extend([O[0],O[3]])
    b.extend([4,4])
    for m in range(4):
        M.append([int(sum(s)==3 and red(s)==3 and x!=3 and s[0]==m)
                  for s,x,_ in V]+[0]*len(L))
    for m in range(4):
        for j in range(5):
            M.append([0]*len(V)+[int(t[0]=='four' and red(t[1])==4
                            and t[1][0]==m and sum(t[2])==j) for t in L])
    zero = [0]*len(M[0])
    rhs = b+[0]*24
    require(len(rhs)==len(M))
    cuts = [(upper(M,rhs,zero,w),w[len(b):]) for w in data['four']]

    last = [0]*len(V)+[int(t[0]=='four' and red(t[1])==0
                            and sum(t[2])>=2) for t in L]
    w = data['last']
    final = upper(M+[last],rhs+[0],zero,w),w[len(b):-1]
    return cuts,final


def four_swaps(data):
    cuts, final = exclusions(data)
    sets = [s for s in range(64) if s.bit_count()==3]
    fours = [s for s in range(64) if s.bit_count()==4]
    size = [s.bit_count() for s in range(64)]
    remaining = 0
    checked = 0
    cache = {}

    def tests(mark, edges, profile):
        sig = [0]*24
        for t in edges:
            sig[size[t&mark]] += 1
        for q,j in profile:
            sig[4+5*size[q&mark]+j] += 1
        key = tuple(sig)
        if key not in cache:
            first = any(d+dot(w,sig)<0 for d,w in cuts)
            d,w = final
            cache[key] = first,d+dot(w,sig)<0
        return cache[key]

    for edges in combinations(sets,4):
        checked += 1
        profile = [(q,sum(t&q==t for t in edges)) for q in fours]
        ok_last = False
        for mark in sets:
            excluded,second = tests(mark,edges,profile)
            if excluded:
                break
            ok_last |= second
        else:
            remaining += 1
            # All surviving patterns have no two swaps on a four-set.
            # By color exchange this also holds on the blue side.
            require(all(j<=1 for q,j in profile))
            require(ok_last)
    print('four-swap patterns',checked,'after first cuts',remaining,'final',0)
    require((checked,remaining)==(4845,30))


def extensions():
    # Mixed swaps with two vertices of the first color.
    colors = range(6)
    for special in combinations(colors,2):
        pairs = sorted(set(combinations(range(3),2)) | {special})
        rows = [combinations(colors, int(e[1]<3)+3*int(e==special)) for e in pairs]
        for cols in product(*rows):
            if any((sum(j in col for col in cols) - (j<3)) % 3 for j in colors):
                continue
            cells = Counter((i,j) for e,col in zip(pairs,cols) for i in e for j in col)
            matrix = tuple(cells[i,j]%3 for i in colors for j in colors)
            yield matrix, [(e,j) for e,col in zip(pairs,cols) for j in col]


def fourteen(data):
    M,b,V = system(6,6,L=2,mark=(3,3),prefix=2,labels=True)
    keep = []
    groups = defaultdict(list)
    for i,(s,x,y) in enumerate(V):
        r = red(s)
        if sum(s)==3 and (x,y) not in ((r,6-r),(3-r,3+r)):
            continue
        if sum(s)==3 and x!=r:
            groups['swap',s].append(len(keep))
        if sum(s)==4:
            d = (x+6-y)//2
            groups['four',s,(4-d if x%2 else d)%3].append(len(keep))
        keep.append(i)
    M = [[row[j] for j in keep] for row in M]
    for idx in groups.values():
        row = [0]*len(keep)
        for i in idx:
            row[i] = 1
        M.append(row)

    def pattern(t):
        return tuple(sum(i//3==g for i in t) for g in (0,2,1,3))

    table = defaultdict(list)
    for key,L in extensions():
        table[key].append(L)
    profiles = Counter()
    for key,A in extensions():
        transposed = tuple(key[6*j+i] for i in range(6) for j in range(6))
        for B in table[transposed]:
            swaps = {(0,1,2),(6,7,8)}
            swaps.update(e+(6+j,) for e,j in A)
            swaps.update((j,6+e[0],6+e[1]) for e,j in B)
            counts = Counter(('swap',pattern(t)) for t in swaps)
            for q in combinations(range(12),4):
                odd = sum((sum(i<6 for i in t)+int(t in swaps))%2
                          for t in combinations(q,3))
                counts['four',pattern(q),odd%3] += 1
            profiles[tuple(counts[k] for k in groups)] += 1
    require(len(profiles)==1 and sum(profiles.values())==81)
    value = upper(M,b+list(next(iter(profiles))),[0]*len(keep),data['fourteen'],2048)
    print('fourteen swaps',sum(profiles.values()),'cases',len(profiles),'profile',value)
    require(value<0)


if __name__=='__main__':
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    main_bounds(data)
    four_swaps(data)
    fourteen(data)
