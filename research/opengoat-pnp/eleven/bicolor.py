"""Exact star-profile certificates for one reversed RR and one reversed BB."""
from pathlib import Path
from itertools import product, combinations
from collections import defaultdict
from functools import lru_cache
import json
from parity import splits
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from flowproof import pred, system, require
from ranks import PURE, MIX


def subv(v,n):
    if not v:
        if n==0:
            yield ()
        return
    for i in range(max(0,n-sum(v[1:])),min(v[0],n)+1):
        for w in subv(v[1:],n-i):
            yield (i,)+w


def stars(q,red):
    n = 3 if red else 4
    for a in subv(q[4:11],n):
        for b in subv(q[11:17],9-n):
            v = a+b
            odd = sum(t*(x%2) for t,(x,y) in zip(v,PURE+MIX))
            if (odd-(3 if red else 5))%3 == 0:
                yield q+v


def possible(q,r,b,split):
    return all(a <= u <= n-c for a,n,c,u in zip(r,q[4:],b,split,strict=True))


@lru_cache(maxsize=3)
def basic(stage):
    red,blue = stage=='red',stage=='blue'
    if red:
        P,C = (2,3,6),(1,1,0)
    elif blue:
        P,C = (2,5,4),(0,1,0)
    else:
        P,C = (2,3,2,4),(1,1,0,0)
    A,b,m,states = system(5,'custom',(P,C,8),True)
    def reds(s):
        return sum(v*c for v,c in zip(s,C))
    def ok(s,x,y):
        i = reds(s)
        if sum(s)==2:
            if not blue and s[0]==2:
                return (x,y)==(0,7)
            if (blue and s[0]==2) or (not red and not blue and s[2]==2):
                return (x,y)==(2,1)
            if red and i==0 and (x,y)==(2,1):
                return True
            if blue and i==2 and (x,y)==(0,7):
                return True
            return (x,y)==(i,5-i)
        return sum(s)!=3 or pred(3,x,y)==i*(3-i)%3
    ids = [i for i,v in enumerate(states) if ok(*v)]
    V = [states[i] for i in ids]
    A = [[row[i] for i in ids] for row in A]
    K = [[int(sum(s)==2 and reds(s)==i and x==2-i and y==t) for s,x,y in V]
         for i in (0,2) for t in (1,7)]
    def profile(f):
        return [[int(sum(s)==3 and (x,y)==(u,v) and f(s))
                 for s,x,y in V] for u,v in PURE+MIX]
    K += profile(lambda s:True)
    K += profile(lambda s:s[0]==2)
    if not (red or blue):
        K += profile(lambda s:s[2]==2)
        K += profile(lambda s:reds(s)>=2)
    return A,b,m,V,K


def model(stage):
    if stage in ('red','blue'):
        return basic(stage)
    A,b,m,V,K = basic('split')
    if stage=='join':
        return A,b,m,V,K[:43]
    if stage=='split':
        return A,b,m,V,K
    return refine(stage,A,b,m,V,K.copy())


def sparse(rows):
    return [[(i,t) for i,t in enumerate(row) if t] for row in rows]


def bound(M,w):
    A,b,m,K,n = M
    r = len(K)
    require(len(w)==len(A)+r and all(type(t) is int for t in w))
    require(all(t>=0 for t in w[r+m:]))
    c = [0]*n
    for u,row in zip(w,K+A):
        if u:
            for i,t in row:
                c[i] += u*t
    # The low-half counts are nonnegative and sum to 1024.
    return w[:r],sum(t*u for t,u in zip(b,w[r:]))-1024*min(c)


def screen(candidates,stage,certs):
    A,b,m,V,K = model(stage)
    M = sparse(A),b,m,sparse(K),len(V)
    live = list(candidates)
    n = len(live)
    for w in certs[stage]:
        v,d = bound(M,w)
        live = [q for q in live if d+sum(t*u for t,u in zip(q,v,strict=True))>=0]
    print(stage,n,len(live),flush=True)
    return live


def first(rows,apply):
    # Columns 0..3 encode pair reversals. The next four 13-entry inventories
    # count all triples, triples through RR, triples through BB, and triples
    # with at least two reds, in that order. Each uses PURE followed by MIX.
    groups = defaultdict(list)
    for row in rows:
        if row[:4]==(1,0,0,1):
            groups[row[:17]].append(row[17:])
    require(len(groups)==15 and sum(map(len,groups.values()))==5852)
    red = apply([r for q in groups for r in stars(q,True)],'red')
    blue = apply([b for q in groups for b in stars(q,False)],'blue')
    pairs = []
    for r,b in product(red,blue):
        q = r[:17]
        if q==b[:17] and any(possible(q,r[17:],b[17:],u) for u in groups[q]):
            pairs.append(r+b[17:])
    joint = apply(pairs,'join')
    return apply([p+u for p in joint for u in groups[p[:17]]
                  if possible(p[:17],p[17:30],p[30:43],u)],'split')


def onehot(n,i):
    return tuple(int(i==j) for j in range(n))


def states(k):
    return [(x,y) for x in range(k+1) for y in range(12-k) if (x+y)%2]


def red_face(q):
    # Every red triple is odd, hence the predecessor residue on red quartets is 1.
    x,y = states(5)[q[-21:].index(1)]
    quartets = [(u,v) for u,v in states(4) if pred(4,u,v)==1]
    for a,b in product(subv((2,)*7,2),subv((3,)*7,3)):
        s = [i+j for i,j in zip(a,b)]
        if sum((u%2)*t for (u,v),t in zip(quartets,s))%3!=pred(5,x,y):
            continue
        if sum((2**u+2**v)*t for (u,v),t in zip(quartets,s))==3*34+2**x+2**y:
            yield q+a+b


def refine(stage,A,b,m,V,K):
    def indicator(f):
        return [int(f(s,x,y)) for s,x,y in V]
    def single(S):
        return [indicator(lambda s,x,y: s==S and (x,y)==z) for z in states(sum(S))]
    def triples(S):
        return [indicator(lambda s,x,y:s==S and (x,y)==z) for z in MIX]
    K += triples((2,0,1,0))+triples((1,0,2,0))+single((2,0,2,0))

    # RR+v is odd for every v. Known predecessors contribute two.
    E = []
    for u in product(range(3),repeat=3):
        if sum(u)==2:
            E.append([int(s[1:]==u)*(
                int(s[0]==2)*((pred(4,x,y)-2)%3) - int(s[0]==1)*(x%2))
                for s,x,y in V])
    A,b,m = E+A,[0]*len(E)+b,m+len(E)
    if stage=='over':
        return A,b,m,V,K

    # Odd indicators of the nine BB extensions, grouped by exceptional red,
    # other red and other blue. Within groups their order is arbitrary.
    K.append(indicator(lambda s,x,y:s==(0,3,0,0) and (x,y)==(0,5)))
    labels = [0,0,1,0,0,1,1,1,1] if stage=='env0' else [0,0,0,0,0,0,0,1,1]
    groups = [0,0,1,1,1,2,2,2,2]
    for u in product(range(3),repeat=3):
        if sum(u)!=2:
            continue
        L = [labels[i]+labels[j] for i,j in combinations(range(9),2)
             if tuple((groups[i],groups[j]).count(t) for t in range(3))==u]
        for t in range(3):
            lower,upper = [],[]
            for s,x,y in V:
                use = (s[0],s[1],s[3])==u
                c = (x%2)*int(s[2]==1)
                lower.append(int(use)*(int(s[2]==2)*((pred(4,x,y)-t)%3)-c))
                upper.append(int(use)*(c-int(s[2]==2)*(2-(2-pred(4,x,y)+t)%3)))
            A += [lower,upper]
            b += [sum((v-t)%3 for v in L),sum((t-v)%3 for v in L)]
    if stage in ('env0','env2'):
        return A,b,m,V,K

    K.append(indicator(lambda s,x,y:s==(0,0,0,3) and x==3))
    K += single((0,0,0,4))
    if stage=='normal':
        return A,b,m,V,K

    invalid = indicator(lambda s,x,y:sum(s)==4 and s[0]+s[1]==4 and pred(4,x,y)!=1)
    K += single((2,3,0,0))
    if stage=='face':
        for S in ((1,3,0,0),(2,2,0,0)):
            for z in states(4):
                if pred(4,*z)==1:
                    K.append(indicator(lambda s,x,y:s==S and (x,y)==z))
    return [invalid]+A,[0]+b,m+1,V,K


def overlap(q):
    # Append the two 6-entry inventories on RR + marked blue and BB +
    # marked red, then the indicator vector for the state on RR union BB.
    for r,b in product(subv(q[24:30],2),subv(q[37:43],2)):
        j = sum((x%2)*(a+c) for (x,y),a,c in zip(MIX,r,b))
        for i,z in enumerate(states(4)):
            if pred(4,*z)==j%3:
                yield q+r+b+onehot(20,i)


def second(raw,apply):
    cases = []
    for q in raw:
        if q[4]==16:
            # A nonmarked red v has RRv=(3,8), all other red triples through
            # it have R=4. Five low mixed triples all use the marked BB.
            require(q[17:24]==(2,0,0,0,0,0,1))
            require(q[43:50]==(2,0,0,0,0,7,1))
            require(q[11]==q[37]==5 and q[15]==0)
            incidence = -21*6+6*52+(415-52)-6*(96-6)+21*11
            require(88+5*4+24*4+14*4+1>incidence)
            continue
        require(q[4]==14 and q[17:30]==(0,0,3,0,0,0,0,0,0,0,0,0,6))
        cases.extend(overlap(q))
    rows = apply(cases,'over')
    groups = {0:[],2:[]}
    for q in rows:
        require(q[62:68]==(2,0,0,0,0,0))
        require(q[30:43] in ((0,0,0,0,0,4,0,4,0,0,0,0,1),
                            (2,0,0,0,0,2,0,5,0,0,0,0,0)))
        groups[q[30]].extend(q+(i,) for i in (0,1) if i<=q[43])
    require(not apply(groups[0],'env0'))
    rows = apply(groups[2],'env2')
    cases = []
    for q in rows:
        require(q[4:11]==(14,0,3,0,0,13,0))
        for j in range(5):
            for i,z in enumerate(states(4)):
                if pred(4,*z)==j%3:
                    cases.append(q+(j,)+onehot(20,i))
    rows = apply(cases,'normal')
    for q in rows:
        require(q[43:50]==(0,0,3,0,0,7,0))
    cases = [q+onehot(21,i) for q in rows for i in range(21)]
    rows = apply(cases,'red5')
    require(not apply([s for q in rows for s in red_face(q)],'face'))


if __name__=='__main__':
    certs = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    def apply(rows,stage):
        return screen(rows,stage,certs)
    second(first(splits(),apply),apply)
