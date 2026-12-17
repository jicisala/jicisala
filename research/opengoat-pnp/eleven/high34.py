# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Refine the two-low-pair graph for inventories 12, 34 and 35."""
import json
from pathlib import Path
import blueeven as be
from few import triple_states
from fourth2 import case, marginals, quads
from flowproof import require, system
import graph2
import high30
import orbit38


def model34(k, stage):
    # High edge uv, low edge uc. Second low edge de (k=1) or vd (k=2).
    if stage==0:
        sizes = (1,1,1,6,1,1)
    else:
        sizes = (1,1,1,2,4,1,1) if k==1 else (1,1,1,1,5,1,1)
    colors = (0,)*(len(sizes)-2)+(1,1)
    rows,b,m,states = system(2,'custom',(sizes,colors,7),True)
    low = case(34)
    Q = quads(list(marginals()))
    groups = triple_states(low)

    def keep(t,x,y):
        size,a = sum(t),sum(t[-2:])
        if size==2 and not a:
            if t[0] and t[1]:
                return (x,y)==(2,7)
            if t[0] and t[2]:
                return (x,y)==(2,1)
            if stage:
                edge = (k==1 and t[3]==2) or (k==2 and t[1] and t[3])
                return (x,y)==((2,1) if edge else (0,5))
            if t[0] or t[2] or (k==1 and t[1]):
                return (x,y)==(0,5)
            return (x,y) in ((0,5),(2,1))
        if size==3 and a==2 and bool(t[0])!=((x,y)==(3,6)):
            return False
        if size==4 and a==2:
            return (x,y) in Q
        return size>3 or low.get(((a,size-a),x,y),0)>0

    ix = [i for i,u in enumerate(states) if keep(*u)]
    rows = [[row[i] for i in ix] for row in rows]
    fields = [(t,x,y,sum(t),sum(t[-2:])) for i in ix for t,x,y in [states[i]]]
    fixed = [[int(l==2 and (x,y)==(2,1)) for t,x,y,l,a in fields]]
    rhs = [2]
    if not stage:
        fixed.append([int(l==2 and t[1] and (x,y)==(2,1)) for t,x,y,l,a in fields])
        rhs.append(k-1)
    for z,G in enumerate(groups):
        for X,Y,n in G:
            if n:
                fixed.append([int(l==3 and a==z and (x,y)==(X,Y))
                              for t,x,y,l,a in fields])
                rhs.append(n)

    # Record fields in exactly the order of orbit38.assignments.
    ext = [[int(l==2 and t[0] and (x,y)==(2,j))
            for t,x,y,l,a in fields] for j in (1,7)]
    ext += [[int(l==3 and t[0] and a==z and (x,y)==(X,Y))
             for t,x,y,l,a in fields] for z,G in enumerate(groups) for X,Y,n in G]
    ext += [[int(l==4 and a==2 and (x if h==0 else y)==j)
             for t,x,y,l,a in fields] for h,d in enumerate((5,8)) for j in range(d)]
    ext += [[int(l==4 and a==2 and t[0] and (x,y)==q)
             for t,x,y,l,a in fields] for q in Q]
    ext += [[int(l==3 and a==1 and t[-2] and (t[0] or not h) and (x,y)==(X,Y))
             for t,x,y,l,a in fields] for h in (0,1) for X,Y,n in groups[1]]
    return ext+fixed+rows,[0]*len(ext)+rhs+b,len(ext)+len(fixed)+m,len(ext)


def model12(k):
    # The first block for k=0, or the first two for k>0, form the high pair.
    sizes = ((2,2,2,3,1,1),(1,1,1,2,4,1,1),(1,1,1,1,5,1,1))[k]
    colors = (0,)*(len(sizes)-2)+(1,1)
    rows,b,m,states = system(2,'custom',(sizes,colors,7),True)
    low = case(12)
    groups = triple_states(low)
    h = 1 if k==0 else 2

    def keep(t,x,y):
        size,a = sum(t),sum(t[-2:])
        if size==2 and not a:
            if sum(t[:h])==2:
                return (x,y)==(2,7)
            edge = ((t[1]==2 or t[2]==2),
                    (t[0] and t[2] or t[3]==2),
                    (t[0] and t[2] or t[1] and t[3]))[k]
            return (x,y)==((2,1) if edge else (0,5))
        return size>3 or low.get(((a,size-a),x,y),0)>0

    ix = [i for i,u in enumerate(states) if keep(*u)]
    rows = [[row[i] for i in ix] for row in rows]
    fields = [(t,x,y,sum(t),sum(t[-2:])) for i in ix for t,x,y in [states[i]]]
    fixed,rhs = [],[]
    for z,G in enumerate(groups):
        for X,Y,n in G:
            if n:
                fixed.append([int(l==3 and a==z and (x,y)==(X,Y))
                              for t,x,y,l,a in fields])
                rhs.append(n)
    ext = [[int(l==3 and a==1 and t[-2] and (x,y)==(X,Y))
            for t,x,y,l,a in fields] for X,Y in high30.quiet2.S]
    return ext+fixed+rows,[0]*len(ext)+rhs+b,len(ext)+len(fixed)+m,len(ext)


def screen(j, k, stage, pool, cuts):
    rows,b,m,n = model34(k,stage) if j==34 else model12(k)
    require(all(len(x)==n for x in pool))
    initial = len(pool)
    for record in cuts:
        w = be.expand(record,len(rows))
        require(min(w[m:])>=0)
        total = [0]*len(rows[0])
        for i,x in record:
            total = [a+x*t for a,t in zip(total,rows[i],strict=True)]
        gap = be.dot(w,b)-1024*min(total)
        pool = [row for row in pool if gap+be.dot(w[:n],row)>=0]
    print(j,k,stage,initial,len(cuts),len(pool))
    return pool


def verify():
    old = json.loads(Path(orbit38.__file__).with_suffix('.json').read_text())
    cert = json.loads(Path(__file__).with_suffix('.json').read_text())
    rows = [a for a in orbit38.assignments(34) if a[1]==1]
    pool = orbit38.verify_rows(34,1,False,old['34'][1],rows)
    require(len(pool)==207 and all(row[:2]==(1,1) for row in pool))
    for k in (1,2):
        a,b = cert['34'][k-1]
        keep = screen(34,k,0,pool,a)
        require(not screen(34,k,1,keep,b))

    require([i for i,row in enumerate(graph2.EXPECTED) if 35 in row]==[1])
    a,b,c = cert['35']
    pool = high30.screen(35,0,list(high30.on_pair(35)),a)
    pool = high30.screen(35,1,list(high30.refine(35,pool)),b)
    require(not high30.screen(35,2,pool,c))

    div = list(high30.quiet2.divisions(2,12,high30.DATA))
    require(div==[((0,0,30,3,1,2),(0,1,30,5,0,0))])
    for k in (0,1,2):
        require(not screen(12,k,0,[div[0][0]],cert['12'][k]))

    high = set().union(*graph2.EXPECTED)-{12,30,32,34,35,38}
    require(high=={10,23})
    for j in sorted(high):
        blue,one,two = triple_states(case(j))
        count = sum(n for x,y,n in blue if (x,y)==(2,7))
        W = sum(n for x,y,n in blue if x%2)
        zeros = sum(n for G in (blue,one,two) for x,y,n in G if y==0)
        require(not any(n for x,y,n in blue if y==0))
        total7 = sum(n for G in (blue,one,two) for x,y,n in G if y==7)
        require(total7=={10:9,23:3}[j])
        require(not any(n for x,y,n in one if y==7))
        require(not any(n for x,y,n in two if y==0))
        print(j,count,W,zeros,total7)
        require((count,W,zeros)=={10:(8,25,2),23:(3,40,0)}[j])


    remaining = (range(7),range(1,5),(10,23,39,41,42,43,47,48,49))
    changes = []
    for i,group in enumerate(remaining):
        for j in group:
            z = high30.DATA[i]['remaining'][j]
            changes.append(sum(z[k] for k in (2,3,6,7,8,9,10,15,16,17)))
    require(len(changes)==20 and min(changes)==37 and max(changes)==67)


if __name__=='__main__':
    verify()
