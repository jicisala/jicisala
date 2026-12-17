# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Integer certificates for the two-red inventories 34 and 38."""
import json
from itertools import product
from pathlib import Path
import blueeven as be
import few
from flowproof import require, system
from fourth2 import case, inputs, marginals, quads

def splits(index):
    low = case(index)
    labels = be.population((2, 3))[-1]
    old = {k: low[u] for k,u in enumerate(labels) if u in low}
    marked = be.red_rows(labels)[-1]
    g = few.triple_states(low)[1]
    for w in be.splits(labels,marked,old):
        a = tuple(w[marked.index(((1,0,2),x,y))] for x,y,n in g)
        b = tuple(n-k for (x,y,n),k in zip(g,a,strict=True))
        if a<=b:
            yield a,b

def assignments(index):
    g = few.triple_states(case(index))[1]
    div = list(splits(index))
    def options(row):
        for a,b in div:
            for q in product(*(range(max(0,r-y),1+min(r,x))
                               for r,x,y in zip(row,a,b,strict=True))):
                if sum(q) == 8 and sum(v for (x,y,n),v in zip(g,q) if not x%2)%3 == 1:
                    yield a+q
    for row in inputs(index):
        for q in options(row[9:15]):
            yield row+q

def marked(index, hit, edge):
    low = case(index)
    P = (1, 2-hit, 6+hit) + (1,1)
    C = (0,0,0) + (1,1)
    rows,b,m,V = system(2,'custom',(P,C,7),True)
    g = few.triple_states(low)
    Q = quads(tuple(marginals()))
    def keep(t,x,y):
        a = sum(t[3:])
        if sum(t) == 2:
            if a:
                return (x,y) == (a,5-a)
            if t[0]==hit and t[1]==2-hit:
                return (x,y)==(2,7)
            return (x,y) in ((0,5),(2,1))
        if sum(t)==3:
            if not low.get(((a,3-a),x,y)):
                return False
            if a==2:
                return bool(t[0]) == ((x,y)==(3,6))
        if sum(t)==4 and a==2:
            return (x,y) in Q
        return True
    ix = [k for k,u in enumerate(V)if keep(*u)]
    V = [V[k]for k in ix]
    rows = [[r[k]for k in ix]for r in rows]
    fields = [(t,x,y,sum(t),sum(t[3:]))for t,x,y in V]
    fixed = [[int(k==2 and (x,y)==(2,1))for t,x,y,k,a in fields]]
    rhs = [2]
    for r,G in enumerate(g):
        for X,Y,n in G:
            if n:
                fixed.append([int(k==3 and a==r and (x,y)==(X,Y))for t,x,y,k,a in fields])
                rhs.append(n)
    ext = [[int(k==2 and t[0] and (x,y)==(2,j))for t,x,y,k,a in fields]for j in (1,7)]
    ext += [[int(k==3 and t[0] and a==r and (x,y)==(X,Y))for t,x,y,k,a in fields]
            for r,G in enumerate(g)for X,Y,n in G]
    ext += [[int(k==4 and a==2 and (x if h==0 else y)==j)for t,x,y,k,a in fields]
            for h,d in enumerate((5,8))for j in range(d)]
    ext += [[int(k==4 and a==2 and t[0] and (x,y)==q)for t,x,y,k,a in fields]for q in Q]
    ext += [[int(k==3 and a==1 and t[3] and (t[0] or not h) and (x,y)==(X,Y))
                 for t,x,y,k,a in fields]for h in (0,1)for X,Y,n in g[1]]
    if edge:
        require(hit==0)
        ext += [[int(k==2 and t[1]==1 and (x,y)==(2,1))for t,x,y,k,a in fields]]
        ext += [[int(k==3 and t[1]==2 and a==1 and (x,y)==(X,Y))for t,x,y,k,a in fields]
                for X,Y,n in g[1]]
        ext += [[int(k==3 and t[1]==1 and a==2 and (x,y)==(X,Y))for t,x,y,k,a in fields]
                for X,Y,n in g[2]]
        ext += [[int(k==3 and t[1]==2 and not a and x%2)for t,x,y,k,a in fields]]
    return ext+fixed+rows,[0]*len(ext)+rhs+b,len(ext)+len(fixed)+m,len(ext)

def extra(index):
    g = few.triple_states(case(index))
    for q in (1,2):
        for a in few.bounded(g[1],2):
            for b in few.bounded([(x,y,n-int((x,y)==(3,6)))for x,y,n in g[2]],2):
                for p in range(8):
                    if (p+sum(n for (x,y,k),n in zip(g[1],a)if x%2))%3==2:
                        yield (q,*a,*b,p)

def verify_rows(index, hit, edge, records, pool):
    rows, b, m, n = marked(index,hit,edge)
    require(all(len(x)==n for x in pool))
    initial = len(pool)
    for record in records:
        w = be.expand(record,len(rows))
        require(min(w[m:])>=0)
        total = [0]*len(rows[0])
        for k,x in record:
            total = [a+x*b for a,b in zip(total,rows[k],strict=True)]
        gap = be.dot(w,b)-1024*min(total)
        pool = [row for row in pool if be.dot(w[:n],row)+gap>=0]
    print(index,hit,int(edge),initial,len(records),len(pool))
    return pool

def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    import graph2
    high = set().union(*graph2.EXPECTED)
    require(len(high)==8)
    counts = {}
    for j in high:
        blue = {(x,y):z for x,y,z in few.triple_states(case(j))[0]}
        if blue.get((1,0),0):
            counts[j] = blue.get((2,7),0)
    require(counts == {34:8,35:6,38:1})
    for index in (34,38):
        pool = list(assignments(index))
        for hit in (0,1):
            rows = [u for u in pool if u[1]==hit]
            left = verify_rows(index,hit,False,data[str(index)][hit],rows)
            if index==38 and not hit:
                expanded = [u+v for u in left for v in extra(index)]
                left = verify_rows(index,hit,True,data['38'][2],expanded)
            if index==34 and hit:
                require(len(left)==207)
                require(all(u[:2]==(1,1) and u[-12:-6]==(0,0,15,0,2,19) for u in left))
            else:
                require(not left)

if __name__=='__main__':
    verify()
