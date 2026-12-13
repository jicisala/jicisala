"""Exact height-eight check for eight red singletons, triangle case."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
from hot8 import SCALE, require, system, expand

# c followed by blocks of seven reds and three blues, possibly subdivided.
PARTS = {
    'all': ((1,7,3), (1,1,0)),
    'rr': ((1,2,5,3), (1,1,1,0)),
    'bb': ((1,7,2,1), (1,1,0,0)),
    'rb': ((1,1,6,1,2), (1,1,1,0,0)),
}

RR = ((0,1),(0,7),(1,0),(1,6),(2,3))
RB = ((0,3),(1,4),(2,5))
BB = ((0,5),(1,2),(2,1),(2,7))
ODD = ((1,0),(1,2),(1,6),(1,8),(3,2),(3,4),(3,8))
EVEN = ((0,3),(0,5),(2,1),(2,5),(2,7))


@lru_cache(None)
def model(key):
    P,C = PARTS[key]
    A,b,m,S = system((P,C))
    tag = [(T[0],sum(T[1:]),sum(h for h,c in zip(T,C) if not c),x,y) for T,x,y in S]
    mark = []
    for T,_,_ in S:
        if key=='all':
            mark.append(1)
        elif key=='rr':
            mark.append(int(T[1]==2))
        elif key=='bb':
            mark.append(int(T[2]==2))
        else:
            mark.append(int(T[1]==T[3]==1))
    labels = [(c,2,t,x,y) for t,L in enumerate((RR,RB,BB))
              for c,Q in enumerate((L,EVEN if t==2 else ODD)) for x,y in Q]
    G = [[int(t==q) for t in tag] for q in labels]
    absent = [int(not c and k==2 and y>=8) for c,k,t,x,y in tag]
    return A,b,m,tag,G,absent,mark


def pregoals(key):
    A,b,m,T,G,absent,mark = model(key)
    t = {'rr':0,'rb':1,'bb':2}[key]
    yield [a*z*int(u[2]==t) for a,z,u in zip(absent,mark,T)], 0


def goals():
    A,b,m,T,G,absent,mark = model('all')
    for i,h in {0:5,1:7,2:2,3:19,4:13,5:3,6:3,9:3,10:3,11:16,
                12:8,14:16,21:15,23:1,24:2}.items():
        yield G[i], h
    def interval(inds,l,h):
        row = [sum(G[i][j] for i in inds) for j in range(len(T))]
        yield row, h
        yield [-u for u in row], -l
    yield from interval((2,3),2,20)
    yield from interval((2,3,13,23),18,41)
    yield from interval((5,6,7,9,10),1,4)
    yield from interval((15,16,17,19,20),0,2)
    yield from interval((5,6,7,9,10,15,16,17,19,20),3,4)
    yield from interval((30,),2,3)


def problem(key,stage):
    A,b,m,T,G,absent,mark = model(key)
    if stage==0:
        return A,b,m
    if stage==1:
        return [absent]+A,[0]+b,m+1
    return G+[absent]+A,[0]*32+b,m+32


def bound(key,stage,g,w):
    A,b,m = problem(key,stage)
    w = expand(w,len(A))
    require(all(x>=0 for x in w[m:]))
    a = [-SCALE*v for v in g]
    for t,row in zip(w,A,strict=True):
        if t:
            for j,x in enumerate(row):
                if x:
                    a[j] += t*x
    return sum(t*y for t,y in zip(w,b,strict=True))-1024*min(a),w[:31]


def check_first(data):
    for key in ('rr','bb','rb','all'):
        formulas = goals() if key=='all' else pregoals(key)
        for (g,u),w in zip(formulas,data[key],strict=True):
            require(bound(key,int(key=='all'),g,w)[0] < SCALE*(u+1))

def R(t):
    x,y = t
    return (2**x+2**y)//3


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


@lru_cache(None)
def options(t,h,j):
    """Return (contribution to the cubic sum, counts) for one color class."""
    low = []
    if t==0:
        for a,b,c in product(range(6),range(8),range(3)):
            z = (a,b,c,h-c,21-h-a-b)
            if min(z)>=0 and z[3]<=19 and z[4]<=13:
                low.append(z)
    if t==1:
        for a in range(9):
            if 0<=21-h-a<=16:
                low.append((a,h,21-h-a))
    if t==2:
        for a,b in product(range(4),range(3)):
            if a+b+h<=3:
                low.append((a,h,b,3-h-a-b))

    high = []
    if t<2:
        for a,b,c,d in product(range(j+1),repeat=4):
            e = j-a-b-c-d
            z = (a,b,c,h-b-e,d,e,21-h-a-c-d)
            if min(z)<0 or z[6]>16-t:
                continue
            if t==0 and max(a,b,d,e)>3:
                continue
            high.append(z)
    elif h:
        high = [(1,0,0,0,2),(0,0,0,1,2)]
    else:
        high = [(0,1,0,0,2),(0,0,1,0,2),(0,0,0,0,3)]
    labels = (RR,RB,BB)[t]
    r = tuple(-R(v) for v in labels)+tuple(R(v) for v in (ODD if t<2 else EVEN))
    return [(dot(r,L+H),L+H) for L,H in product(low,high)]


def classes():
    # h0,h1,h2 count odd pairs among RR,RB,BB. j0,j1 count
    # complements below height eight above RR,RB pairs respectively.
    for h2 in (0,1):
        for h0 in range(3+h2,21,3):
            for h1 in range(4 if h2 else 6,20 if h2 else 16,3):
                if 18<=h0+h1+h2<=41:
                    for j0,j1 in product(range(1,5),range(3)):
                        if 3<=j0+j1<=4:
                            yield h0,h1,h2,j0,j1


def reduce_profiles(cuts):
    from bisect import bisect_left
    n = len(model('all')[3])
    tests = [bound('all',2,[0]*n,w) for w in cuts]

    @lru_cache(maxsize=500000)
    def part(i,j,q):
        return dot(tests[i][1][j:j+len(q)],q)

    @lru_cache(None)
    def groups(h,j):
        # Sort each group by its contribution to the first inequality.
        d = defaultdict(list)
        for a,x in options(0,h,j):
            d[a].append((part(0,0,x),x))
        for group in d.values():
            group.sort()
        return d

    count = 0
    survivors = []
    for h0,h1,h2,j0,j1 in classes():
        d = groups(h0,j0)
        for (b,y),(c,z) in product(options(1,h1,j1),options(2,h2,0)):
            group = d.get(2901-b-c,())
            count += len(group)
            need = -tests[0][0]-part(0,12,y)-part(0,22,z)
            start = bisect_left(group,(need,))
            for _,x in group[start:]:
                for i in range(1,len(tests)):
                    if tests[i][0]+part(i,0,x)+part(i,12,y)+part(i,22,z)<0:
                        break
                else:
                    survivors.append(x+y+z)
    print('candidate profiles',count,'unmarked survivors',len(survivors),flush=True)
    return survivors


def close(survivors,cert):
    for key,idx,w in cert:
        require((key=='rr' and 0<=idx<12) or (key=='rb' and 12<=idx<22))
        _,_,_,_,G,_,mark = model(key)
        g = [x*y for x,y in zip(G[idx],mark,strict=True)]
        k,a = bound(key,2,g,w)
        survivors = [p for p in survivors if not p[idx] or k+dot(a,p)>=SCALE]
    print('marked survivors',len(survivors))
    return survivors


if __name__=='__main__':
    first,cuts,finish = json.loads(Path(__file__).with_suffix('.json').read_text())
    check_first(first)
    require(not close(reduce_profiles(cuts),finish))
