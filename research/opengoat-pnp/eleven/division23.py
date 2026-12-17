# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Two possible red divisions in inventory 23."""
import json
from pathlib import Path
import blueeven as be
from flowproof import require, system
from fourth2 import case
from few import triple_states
import high30
import high34


def graph(k):
    # The first block for k=0, or the first two for k>0, form the high pair.
    sizes = ((2,2,2,3,1,1),(1,1,1,2,4,1,1),(1,1,1,1,5,1,1))[k]
    colors = (0,)*(len(sizes)-2)+(1,1)
    rows,b,m,states = system(2,'custom',(sizes,colors,7),True)
    low = case(23)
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
    rows,b,m,n = graph(k)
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
    cert = json.loads(Path(__file__).with_suffix('.json').read_text())
    d23 = list(high30.quiet2.divisions(2,23,high30.DATA))
    require(len(d23)==3)
    for k in (0,1,2):
        kept = screen(23,k,0,[x for x,y in d23],cert[k])
        require(len(kept)==2)
        for a,b in d23:
            if a in kept:
                require(a[0]==2 and b[0]==4)
    d10 = list(high30.quiet2.divisions(2,10,high30.DATA))
    require(len(d10)==2 and all(a[4]==b[4]==1 for a,b in d10))


if __name__=='__main__':
    verify()
