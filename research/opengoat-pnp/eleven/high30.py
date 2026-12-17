# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""High blue pair tests in the two-red, three-error branch."""
from itertools import product
import json
from pathlib import Path

import blueeven as be
from few import bounded, triple_states
from flowproof import pred, require, system
from fourth2 import case
import graph2
import quiet2

QUADS = tuple((x,y) for x in range(5) for y in range(8) if (x+y)%2)
DATA = json.loads(Path(quiet2.__file__).with_name('three2.json').read_text())


def on_pair(j):
    blue, one, two = triple_states(case(j))
    for u, v, w in product(bounded(blue,7), bounded(one,2), bounded(two,2)):
        count = sum((x%2)*n for states,row in ((blue,u),(one,v))
                    for (x,y,_),n in zip(states,row,strict=True))
        if count%3 == 2:
            yield u+v+w


def refine(j, pool):
    _, one, two = triple_states(case(j))
    for a,b in quiet2.divisions(2,j,DATA):
        for row in pool:
            v,w = row[7:13],row[13:19]
            count = sum((x%2)*n for states,part in ((one,v),(two,w))
                        for (x,y,_),n in zip(states,part,strict=True))
            for p,(x,y,_) in enumerate(one):
                if not v[p] or not a[quiet2.S.index((x,y))]:
                    continue
                if any(n-int(r==p)>b[quiet2.S.index(one[r][:2])]
                       for r,n in enumerate(v)):
                    continue
                for t,n in enumerate(w):
                    if not n:
                        continue
                    for state in QUADS:
                        if pred(4,*state)==count%3:
                            yield row+a+(p,t)+tuple(int(z==state) for z in QUADS)


def model(j, stage):
    # u,v are the endpoints of E, with low pairs uc and de.
    sizes = ((2,7,2), (1,1,7,1,1), (1,1,1,2,4,1,1))[stage]
    last = 1 if stage==0 else 2
    colors = (0,)*(len(sizes)-last)+(1,)*last
    rows,rhs,m,states = system(2,'custom',(sizes,colors,7),True)
    low = case(j)
    blue,one,two = groups = triple_states(low)

    def keep(s,x,y):
        a,k,e = sum(s[-last:]),sum(s),sum(s[:last])
        if k==2 and not a:
            if e==2:
                return (x,y)==(2,7)
            if stage==2:
                incident = (s[0] and s[2]) or s[3]==2
                return (x,y)==((2,1) if incident else (0,5))
            if stage==1 and s[1]:
                return (x,y)==(0,5)
            return (x,y) in ((0,5),(2,1))
        return k>3 or low.get(((a,k-a),x,y),0)>0

    ix = [i for i,z in enumerate(states) if keep(*z)]
    fields = [(s,x,y,sum(s),sum(s[-last:]),sum(s[:last]))
              for i in ix for s,x,y in [states[i]]]
    rows = [[r[i] for i in ix] for r in rows]
    fixed,target = [],[]
    def add(test,n):
        fixed.append([int(test(*z)) for z in fields])
        target.append(n)
    if stage<2:
        add(lambda s,x,y,k,a,e:k==2 and (x,y)==(2,1),2)
        add(lambda s,x,y,k,a,e:k==2 and e==1 and (x,y)==(2,1),1)
    for d,group in enumerate(groups):
        for X,Y,n in group:
            if n:
                add(lambda s,x,y,k,a,e:k==3 and a==d and (x,y)==(X,Y),n)

    ext = [[int(k==3 and a==d and e==min(2,3-a) and (x,y)==(X,Y))
            for s,x,y,k,a,e in fields]
           for d,group in enumerate(groups) for X,Y,_ in group]
    if stage:
        ext += [[int(k==3 and a==1 and s[-2] and (x,y)==(X,Y))
                 for s,x,y,k,a,e in fields] for X,Y in quiet2.S]
        # One set of each composition. Its state index is an integer statistic.
        id1 = {(x,y):i for i,(x,y,_) in enumerate(one)}
        id2 = {(x,y):i for i,(x,y,_) in enumerate(two)}
        ext.append([id1[x,y] if k==3 and s[-2] and e==2 else 0
                    for s,x,y,k,a,e in fields])
        ext.append([id2[x,y] if k==3 and a==2 and s[0] else 0
                    for s,x,y,k,a,e in fields])
        ext += [[int(k==4 and a==2 and e==2 and (x,y)==state)
                 for s,x,y,k,a,e in fields] for state in QUADS]

    return ext+fixed+rows,[0]*len(ext)+target+rhs,len(ext)+len(fixed)+m,len(ext)


def screen(j, stage, pool, cuts):
    rows,b,m,n = model(j,stage)
    require(all(len(row)==n for row in pool))
    size = len(pool)
    for cut in cuts:
        w = be.expand(cut,len(rows))
        require(min(w[m:])>=0)
        total = [0]*len(rows[0])
        for i,v in cut:
            total = [a+v*t for a,t in zip(total,rows[i],strict=True)]
        gap = be.dot(w,b)-1024*min(total)
        pool = [row for row in pool if gap+be.dot(w[:n],row)>=0]
    print(j,stage,size,len(cuts),len(pool))
    return pool


def verify():
    cert = json.loads(Path(__file__).with_suffix('.json').read_text())
    for j in (30,32):
        require([i for i,row in enumerate(graph2.EXPECTED) if j in row]==[1])
        a,b,*last = cert[str(j)]
        pool = screen(j,0,list(on_pair(j)),a)
        pool = screen(j,1,list(refine(j,pool)),b)
        if j==30:
            pool = screen(j,2,pool,last[0])
        require(not pool)
    high = set().union(*graph2.EXPECTED)-{30,32,38}
    require(high=={10,12,23,34,35})
    expected = {10:(8,25),12:(8,31),23:(3,40),34:(8,25),35:(6,31)}
    for j in sorted(high):
        blue = triple_states(case(j))[0]
        count = sum(n for x,y,n in blue if (x,y)==(2,7))
        W = sum(n for x,y,n in blue if x%2)
        print(j,count,W)
        require((count,W)==expected[j])


if __name__=='__main__':
    verify()
