"""Exact pair-class checks at (5,6) with eight doubled singletons."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from allred56 import ordinary, moments
from eight56 import require, dot, pred, vals, T0, T2

DATA = {}
SCALE = 10**15
T1 = ((0,3),(1,2),(1,8),(2,5),(3,4))
LISTS = (T0,T1,T2)
LIMITS = {
    3: (((2,24),(0,1),(0,7),(0,5),(0,2),(48,68),(0,1)),
        ((0,45),(0,11),(0,0),(0,11),(0,43)),
        ((0,3),(0,1),(0,31),(13,45),(0,1),(0,4))),
    6: (((35,41),(0,0),(0,2),(0,1),(0,0),(77,84),(0,0)),
        ((7,24),(0,3),(0,0),(0,2),(12,28)),
        ((0,1),(0,0),(0,9),(0,9),(0,0),(0,1)))
}
R = tuple(tuple((2**x+2**y)//3 for x,y in L) for L in LISTS)


def size(j,w):
    return (57+3*w+3*comb(w,2),3*w*(8-w),3*(8-w)+3*comb(8-w,2))[j]


def system(w):
    P,C = (w,8-w,3),(1,1,0)
    def keep(S,x,y):
        d,g,b = S
        if sum(S)==2:
            return x%2==0 if d and b else x==d+g
        return True
    parts = list(product(*(range(t+1) for t in P)))
    def comp(S):
        return tuple(p-x for p,x in zip(P,S))
    def choose(S,J):
        return prod(comb(n,j) for n,j in zip(S,J))

    V = []
    for S in parts:
        k,i = sum(S),dot(S,C)
        if k>5:
            continue
        for x in range(k+1):
            if k<=1 and x!=i:
                continue
            for y in range(min(8,11-k)+1):
                if (x+y)%2==0:
                    continue
                if k<=3 and pred(k,x,y)!=(i if k==2 else S[1]*S[2] if k==3 else 0):
                    continue
                if keep(S,x,y):
                    V.append((S,x,y))
    low = [S for S in parts if sum(S)<=5]
    F = [[int(S==J) for S,x,y in V] for J in low]
    b = [choose(P,J) for J in low]
    mon = sorted((5*r+4*s+6*u+5*v,r,s,u,v) for r,s,u,v in product(range(3),repeat=4)
                 if 0<5*r+4*s+6*u+5*v<11)
    def moments(k,x,y):
        f,r,g,t = vals(k,x,y)
        return [f**i*r**j*g**l*t**h for d,i,j,l,h in mon]
    values = [(moments(sum(S),x,y),moments(11-sum(S),y,x)) for S,x,y in V]
    for J in parts:
        if sum(J)>6:
            continue
        mult = [((-1)**sum(S)*choose(S,J),(-1)**sum(S)*choose(comp(S),J)) for S,x,y in V]
        for j,(d,*_) in enumerate(mon):
            if d+sum(J)<11:
                row = [a*u[j]-c*w[j] for (a,c),(u,w) in zip(mult,values)]
                if any(row):
                    F.append(row)
                    b.append(0)
    ne = len(b)

    # The two incidence inequalities for each direction at every stratum.
    oriented = {}
    for i,(S,x,y) in enumerate(V):
        oriented.setdefault(S,[]).append((i,x,y))
        oriented.setdefault(comp(S),[]).append((i,y,x))
    for J in parts:
        k = sum(J)
        for shift,n in ((-1,k),(1,11-k)):
            if not n:
                continue
            lo,hi = [0]*len(V),[0]*len(V)
            for h,v in enumerate(J):
                T = list(J)
                T[h] += shift
                for j,x,y in oriented.get(tuple(T),()):
                    count = (P[h]-v+1 if shift<0 else v+1)*(x%2)
                    lo[j] -= count
                    hi[j] += count
            for j,x,y in oriented.get(J,()):
                r = pred(k,x,y)
                if shift>0:
                    r = (5+x%2-r)%3
                lo[j] += r
                hi[j] -= n-(n-r)%3
            for row in (lo,hi):
                if any(row):
                    F.append(row)
                    b.append(0)
    return F,b,ne,V


def tests(w,V):
    def bounds(tag,c,l,h,n):
        if l:
            yield tag+' low',[-v for v in c],1-l
        if h<n:
            yield tag+' high',c,h+1
    yield from bounds('t',[int(S==(1,0,1) and x==0) for S,x,y in V],
                      *( (0,5) if w==3 else (6,7) ),3*w)
    for j,L in enumerate(LISTS):
        for i,z in enumerate(L):
            c = [int(sum(S)==3 and S[1]*S[2]==j and (x,y)==z) for S,x,y in V]
            yield from bounds(f'{j} {i}',c,*LIMITS[w][j][i],size(j,w))


def weights(name,A,b,n,c,limit):
    return DATA[name]


def certify(w):
    A,b,n,V = system(w)
    count = 0
    for tag,c,limit in tests(w,V):
        z = [0]*len(A)
        for i,v in weights(f'{w} {tag}',A,b,n,c,limit):
            require(type(i) is int and 0<=i<len(A) and type(v) is int)
            z[i] = v
        require(all(v>=0 for v in z[n:]))
        slack = min(dot(z,col)-SCALE*cost for col,cost in zip(zip(*A),c,strict=True))
        require(dot(z,b)-1024*min(slack,0)<SCALE*limit)
        count += 1
    print(w,"changed red vertices,",count,"certified bounds")


def in_range(counts,w,j):
    return all(a<=x<=b for x,(a,b) in zip(counts,LIMITS[w][j],strict=True))


def vectors(w,j):
    # Use a widest interval to solve the total equation.
    limits = LIMITS[w][j]
    r = max(range(len(limits)),key=lambda h:limits[h][1]-limits[h][0])
    for v in product(*(range(a,b+1) for h,(a,b) in enumerate(limits) if h!=r)):
        u = v[:r]+(size(j,w)-sum(v),)+v[r:]
        if in_range(u,w,j):
            yield u


def minus(v,u):
    return tuple(a-b for a,b in zip(v,u,strict=True))


def residues(v):
    return (32*v[0]-v[1])%63,v[2]%63


def populations(w):
    pool = defaultdict(list)
    for p in vectors(w,1):
        x = moments(3,T1,p)[:4]
        pool[residues(x)].append((p,x))
    for t in (range(6) if w==3 else (6,7)):
        target = (667+84*w-42*t,1382+294*w-147*t,-5895+225*(w-t),(4*(w-t)-8)%7)
        for q in vectors(w,2):
            gap = minus(target,moments(3,T2,q)[:4])
            for p,x in pool[residues(gap)]:
                for o in ordinary(size(0,w),minus(gap,x)):
                    if in_range(o,w,0):
                        yield t,o,p,q


# The remainder concerns w=3. A composition records the numbers from D, G, B.
P = (3,5,3)
PARTS = tuple(S for S in product(range(4),repeat=3) if sum(S)==3)
PAIRS = tuple(S for S in product(range(3),repeat=3) if sum(S)==2)


def group(S):
    return S[1]*S[2]


def r(v,j=0):
    return dot(v,R[j])


def odd(v,j):
    return sum(a*(x%2) for a,(x,y) in zip(v,LISTS[j],strict=True))


def succ(J):
    return (5+group(J)-J[0]-J[1])%3


def subsets(S,J):
    return prod(comb(x,y) for x,y in zip(S,J))


@lru_cache(None)
def splits(u,n):
    # Split an available vector into two parts, the first having total n.
    j = max(range(len(u)),key=u.__getitem__)
    out = []
    for v in product(*(range(min(x,n)+1) for i,x in enumerate(u) if i!=j)):
        t = n-sum(v)
        if 0<=t<=u[j]:
            a = v[:j]+(t,)+v[j:]
            out.append((a,minus(u,a)))
    return out


def balanced(v):
    for J in PAIRS:
        need = subsets(P,J)*succ(J)
        total = sum(subsets(S,J)*odd(z,group(S)) for S,z in zip(PARTS,v))
        if (total-need)%3:
            return False
    return True


def separate(t,o,p,q):
    # Count R with multiplicity equal to the number of D or B vertices.
    d = 954-72*t-r(p,1)
    b = 1089-72*t-r(p,1)-r(q,2)
    if (odd(p,1)-odd(q,2))%3:
        return
    for gbb,ggb in splits(q,15):
        for bbb,a in splits(o,1):
            for dbb,c in splits(a,9):
                if (odd(dbb,0)+odd(gbb,2))%3:
                    continue
                target = b-r(gbb,2)-3*r(bbb)-2*r(dbb)
                for ddb,e in splits(c,9):
                    if r(ddb)!=target or (2*odd(ddb,0)+2*odd(dbb,0)+odd(p,1))%3:
                        continue
                    for ddd,f in splits(e,1):
                        residual = d-r(dbb)-2*r(ddb)-3*r(ddd)
                        for ddg,h in splits(f,15):
                            if (odd(ddg,0)+odd(ddb,0))%3:
                                continue
                            for ggg,dgg in splits(h,10):
                                if r(dgg)+2*r(ddg)!=residual:
                                    continue
                                v = (bbb,gbb,ggb,ggg,dbb,p,dgg,ddb,ddg,ddd)
                                if balanced(v):
                                    yield t,v


def stars(t,v,h):
    # A vertex in block h. Its local count on each class is prescribed.
    pools = []
    for S,z in zip(PARTS,v,strict=True):
        n = subsets(P,S)*S[h]//P[h]
        j = group(S)
        part = []
        for u,_ in splits(z,n):
            incidences = tuple((S[i]-int(i==h))*odd(u,j) for i in range(3))
            part.append((u,r(u,j),incidences))
        pools.append(part)
    targets = tuple((P[j]-int(j==h))*succ(tuple(int(i==h)+int(i==j) for i in range(3)))
                    for j in range(3))
    for cols in product(*pools):
        delta = (318,228,363)[h]-9*t-sum(y for x,y,z in cols)
        if delta%45 or not 0<=delta<=45*min(3,t)*(h!=1):
            continue
        if any((sum(u[j] for x,y,u in cols)-targets[j])%3 for j in range(3)):
            continue
        yield (delta//45,)+sum((x for x,y,z in cols),())


def realized(t,v,h):
    W = list(stars(t,v,h))
    target = (t*int(h!=1),)+sum((tuple(q*S[h] for q in z) for S,z in zip(PARTS,v)),())
    def rec(i,n,left):
        if not n:
            return not any(left)
        for j in range(i,len(W)):
            tail = minus(left,W[j])
            if min(tail)>=0 and rec(j,n-1,tail):
                return True
        return False
    return rec(0,P[h],target)


def main():
    certify(6)
    require(not list(populations(6)))
    print("Six changed red vertices excluded")
    certify(3)
    V = list(populations(3))
    W = [u for q in V for u in separate(*q)]
    print(len(V),"combined profiles,",len(W),"separated profiles")
    require(all(not all(realized(t,v,j) for j in range(3)) for t,v in W))


if __name__=='__main__':
    DATA.update(json.loads(Path(__file__).with_suffix('.json').read_text()))
    main()
    print("All checks passed.")
