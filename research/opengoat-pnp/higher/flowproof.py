"""Exact height and incidence inequalities for caps (5,6), n=11."""
from itertools import product
from math import comb, prod
from pathlib import Path
import json

SCALE = 10**15


def require(value):
    if not value:
        raise ValueError("invalid height certificate")


def pred(k,x,y):
    r = (x+5-y)//2
    return ((k-r) if x%2 else r) % 3


def values(k,x,y):
    f,g,fc,gc = 2**x,2**(k-x),2**y,2**(11-k-y)
    r,t = (f+fc)//3,(g-gc)//3
    return f,g,f*f,r*r,r*f,r*t,t*f,r*g


def system(p,mode,d=0,return_states=False):
    marked = mode in ('single','edges','degree','active','hot11')
    allnine = mode in ('edges','degree','active','hot11')
    H = 11 if mode == 'eleven' else (10 if marked or mode == 'ten' else 9)
    if mode == 'custom':
        P,C,H = d
        require(sum(P)==11 and len(P)==len(C) and sum(a*b for a,b in zip(P,C))==p)
    elif mode == 'hot11':
        P,C = (1,d,10-d),(1,1,1)
    elif mode == 'pair':
        P,C = (d,2-d,p-d,9-p+d),(1,0,1,0)
    elif mode == 'active':
        P,C = (1,p-1-d,d,11-p),(1,1,1,0)
    elif mode == 'degree':
        P,C = (1,1,p-1-d,10-p+d),(1,d,1,0)
    elif marked:
        P,C = (1,p-1,11-p),(1,1,0)
    else:
        P,C = (p,11-p),(1,0)
    parts = list(product(*(range(t+1) for t in P)))
    states = []
    for S in parts:
        k = sum(S)
        if k > 5:
            continue
        i = sum(q*c for q,c in zip(S,C))
        for x in range(k+1):
            if k <= 1 and x != i:
                continue
            for y in range(min(11-k,H)+1):
                if mode == 'eleven' and k == 0 and y != 11:
                    continue
                if (x+y)%2 == 0:
                    continue
                if k <= 2 and pred(k,x,y) != (i if k==2 else 0):
                    continue
                if marked and k==1 and ((y==10) != bool(S[0])):
                    continue
                if mode=='pair' and k==2 and ((y==9) != (sum(S[:2])==2)):
                    continue
                if allnine and S[0]:
                    if k==2 and y!=9:
                        continue
                    if k==3 and pred(k,x,y)==2:
                        continue
                states.append((S,x,y))
    def comp(S):
        return tuple(n-s for n,s in zip(P,S))
    def choose(S,J):
        return prod(comb(s,j) for s,j in zip(S,J))
    V = [(values(sum(S),x,y),values(11-sum(S),y,x)) for S,x,y in states]
    rows,rhs = [],[]
    def add(v,b=0):
        if b or any(v):
            rows.append(v)
            rhs.append(b)
    for J in parts:
        if sum(J) > 5:
            continue
        add([int(S==J) for S,x,y in states],choose(P,J))
        factors = [((-1)**sum(S)*choose(S,J),(-1)**sum(S)*choose(comp(S),J)) for S,x,y in states]
        for t,cap in enumerate((5,6,10,8,9,9,10,10)):
            if cap+sum(J)<11:
                add([s*u[t]-r*v[t] for (s,r),(u,v) in zip(factors,V)])
        if allnine and J[0]==0 and sum(J)==2:
            add([int(S[1:]==J[1:])*(int(pred(3,x,y)==1) if S[0] else -(x%2))
                 for S,x,y in states])
    def Q(S,x):
        return int(S[0]==1 and sum(S)==3 and x%2==0)
    if mode == 'active':
        for h,b in enumerate((0,3*d,2*(11-p)),start=1):
            add([Q(S,x)*S[h] for S,x,y in states],b)
    equality_count = len(rows)
    # Balance odd-neighbor incidences for each oriented stratum.
    size = len(states)
    oriented = {}
    for z,(S,x,y) in enumerate(states):
        oriented.setdefault(S,[]).append((z,x,y))
        oriented.setdefault(comp(S),[]).append((z,y,x))
    for J in parts:
        k = sum(J)
        for change,n in ((-1,k),(1,11-k)):
            if not n:
                continue
            lo,hi = [0]*size,[0]*size
            for h,v in enumerate(J):
                T = list(J)
                T[h] += change
                for z,x,y in oriented.get(tuple(T),()):
                    count = (P[h]-v+1 if change<0 else v+1)*(x%2)
                    lo[z] -= count
                    hi[z] += count
            for z,x,y in oriented.get(J,()):
                r = pred(k,x,y)
                if change>0:
                    r = (5+x%2-r)%3
                lo[z] += r
                hi[z] -= n-(n-r)%3
            add(lo)
            add(hi)
    def cost(S,x,y):
        if mode == 'ten':
            return int(y==10)
        if mode == 'nine':
            return int(y==9)
        if mode == 'single' and p>=8:
            return int(S[0] and sum(S)==2 and y!=9)
        if mode == 'edges':
            return Q(S,x)
        if mode == 'degree':
            return Q(S,x)*S[1]
        return 0
    return rows,rhs,equality_count,states if return_states else [cost(*v) for v in states]


def cases():
    for p in (2,5,8):
        yield (p,'eleven',0),0
    for p in (2,5,8,11):
        yield (p,'ten',0),2
        yield (p,'single',0),0 if p<=5 else 1
        yield (p,'nine',0),1 if p==11 else 2
        if p<11:
            for d in (1,2):
                yield (p,'pair',d),0
        if p>=8:
            yield (p,'edges',0),11
            for d in ([0,1] if p==8 else [1]):
                yield (p,'degree',d),5
            for r in ([4] if p==8 else [4,6]):
                yield (p,'active',r),0


def check(key,weights):
    rows,b,m,c = system(*key)

    require(len(rows)==len(weights) and all(type(w) is int for w in weights))
    require(all(w>=0 for w in weights[m:]))
    def dot(v):
        return sum(w*t for w,t in zip(weights,v,strict=True))
    loss = min(dot(v)-SCALE*x for v,x in zip(zip(*rows),c,strict=True))
    return dot(b)-1024*loss


if __name__=='__main__':
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for key,target in cases():
        value = check(key,data[str(key)])
        print(*key,value)
        require(value<target*SCALE)
