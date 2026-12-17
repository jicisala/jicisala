# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Two-red counts for inventories 40 and 45, indexed from zero."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import blueeven as be
import few
from flowproof import pred, require
from fourth2 import case

Q = tuple((x,y) for x in range(5) for y in range(8)
          if (x+y)%2 and pred(4,x,y))
P = tuple(int(pred(4,x,y)==1) for x,y in Q)
D = tuple(few.R(x,y)-1+2*p for (x,y),p in zip(Q,P))
O = tuple(x%2 for x,y in Q)
S = ((0,1),(0,7),(1,4),(2,3),(3,0),(3,6))
RED = ((0,0,35,0,1,0), (2,1,18,15,0,0))
BLUE = ((1,0),(1,6),(2,1),(2,7),(3,2),(3,8),(0,5))

def divisions(i,j,data):
    block = data[i]
    rr = ((0,1),(0,7),(2,3))[i]
    labels = be.population(rr)[-1]
    low = be.known(labels,be.reduced(labels)[1],block['remaining'][j])
    marked = be.red_rows(labels)
    tests = be.cut_table(marked,block['red'])
    for row in be.splits(labels,marked[-1],low):
        div = tuple(tuple(row[marked[-1].index(((t,1-t,2),x,y))]
                          for x,y in S) for t in (1,0))
        if div[0]<=div[1] and be.passes(row,tests):
            yield div

def initial():
    data = json.loads(Path(__file__).with_name('three2.json').read_text())
    ids = (range(7),range(1,5),
           (10,12,23,30,32,34,35,39,40,41,42,43,45,47,48,49))
    zero = []
    minimum = 165
    for i,js in enumerate(ids):
        for j in js:
            z = data[i]['remaining'][j]
            div = list(divisions(i,j,data))
            if i==2 and j in (40,45):
                require(div==[RED])
                require(z[13:]==[1,0,0,0,0])
            else:
                minimum = min(minimum,sum(z[k] for k in (2,3,6,7,8,9,10,15,16,17)))
            for a,b in div:
                for v in (a,b):
                    count = v[0]+v[1]+v[3]
                    require(count%3==0)
                    if not count:
                        zero.append((i,j))
    require(zero==[(2,40),(2,45)] and minimum==37)
    print("Zero counts",zero,"other inventories have at least",minimum,"parity changes")

def moments(j):
    values = []
    for k in (0,1,6,7,8,9):
        row = [0,0,0]
        for (t,x,y),n in case(j).items():
            if t!=((2,k) if k<=1 else (0,9-k)):
                continue
            if k>1:
                x,y=y,x
            row[0] += n*2**x
            row[1] += n*2**y
            row[2] += n*(2**(2+k-x)-2**(9-k-y))
        values.append(row)
    target = tuple(be.dot(v,(-10,4,1,-4,10,-20)) for v in zip(*values))
    require(target==(165,267,-864))
    return target

def inventories():
    f,h,t = moments(40)
    require(moments(45)==(f,h,t))
    def enum(group,n=18,F=f,H=h,T=t,row=()):
        if not group:
            if n==0:
                yield (F,H,T),row
            return
        x,y=Q[group[0]]
        for r in range(1+min(n,F>>x,H>>y)):
            yield from enum(group[1:],n-r,F-r*2**x,H-r*2**y,
                            T-r*(2**(4-x)-2**(7-y)),row+(r,))
    first,second = [tuple(k for k,p in enumerate(P) if p==v) for v in (1,0)]
    left=defaultdict(list)
    for key,v in enum(first):
        left[key].append(v)
    for (a,b,c),w in enum(second):
        for v in left[f-a,h-b,t-c]:
            d = dict(zip(first+second,v+w,strict=True))
            yield tuple(d[k] for k in range(len(Q)))

def endpoints(total):
    states = tuple((x,y,n) for (x,y),n in zip(Q,total))
    pool = defaultdict(list)
    for c,l,a,b in product(range(2),range(4),range(3),range(2)):
        pool[21-15*c+39+9*l-3*a-3*b].append((c,l,a,b))
    for v in few.bounded(states,8):
        degree = be.dot(v,P)
        if degree not in (3,6) or be.dot(v,O)%3:
            continue
        for c,l,a,b in pool[be.dot(v,D)]:
            if a<degree:
                yield v+(c,l,a,b,degree)

def join(total):
    n = len(Q)
    by = defaultdict(list)
    for v in endpoints(total):
        for k in range(n):
            if v[k] and P[k]:
                by[k].append(v)
    out = defaultdict(set)
    for k,rows in by.items():
        edge = tuple(int(i==k) for i in range(n))
        upper = tuple(t+e for t,e in zip(total,edge))
        for u,v in combinations_with_replacement(sorted(rows),2):
            if u[n]+v[n]>1 or u[n+2]+v[n+2]>2:
                continue
            if any(a+b>c for a,b,c in zip(u,v,upper)):
                continue
            combined = tuple(a+b for a,b in zip(u,v))
            for low in range(1+min(1,u[n+1],v[n+1])):
                if combined[n+1]-low<=3:
                    out[total+combined+edge+(low,)].add(u)
    return out

def blue_states(j):
    g = few.triple_states(case(j))[0]
    require(tuple((x,y) for x,y,n in g)==BLUE)
    return g

@lru_cache(None)
def star(j,key):
    c,l,a,b,degree = key
    g = blue_states(j)
    low = case(j)
    L,H = [sum(few.R(x,y)*n for (s,x,y),n in low.items() if sum(s)==k)
           for k in (1,2)]
    # Total R on 16 one-red triples, plus the two-red triple.
    mixed = 6*(16-degree)-3*b + 43+a+4*(degree-1-a)
    target = H+5*(100-9*l)-6*L+66-mixed-(1 if c else 4)
    excess = 3*sum(n for x,y,n in g if x%2)-18
    out = []
    for v in few.bounded(g,28):
        w = sum(k for k,(x,y,n) in zip(v,g) if x%2)
        if w%3 or not 0<=2*w-degree<=excess:
            continue
        if sum(k*few.R(x,y) for k,(x,y,n) in zip(v,g))==target:
            out.append(v)
    return out

def blue_extensions(j,record):
    n=len(Q)
    first = record[-5:]
    second = tuple(k-u for k,u in zip(record[2*n:2*n+5],first,strict=True))
    g = blue_states(j)
    for common in few.bounded(g,7):
        if sum(k for k,(x,y,n) in zip(common,g) if x%2)%3!=1:
            continue
        for a,b in product(star(j,first),star(j,second)):
            if all(t<=min(x,y) and x+y-t<=total for x,y,t,(_,_,total)
                   in zip(a,b,common,g,strict=True)):
                yield record+a+b+common

if __name__=='__main__':
    initial()
    print("Four-set inventories",len(list(inventories())))
