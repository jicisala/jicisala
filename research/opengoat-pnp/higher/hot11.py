"""A marked-edge reduction for one exceptional red singleton, p=11."""
from flowproof import pred, system, require, SCALE
from itertools import product
from pathlib import Path
import json

LOW = ((0,1),(0,7),(1,0),(1,6),(2,3),(2,9))
HIGH = ((1,0),(1,2),(1,6),(1,8),(3,2),(3,4),(3,8))


def base(d):
    rows, b, m, states = system(11,'hot11',d,True)
    add = [[int(a==1 and t+i==2 and x%2==0) for (a,t,i),x,y in states]]
    # On a set c+T with |T|=3 the predecessor residue equals h(T) mod 2.
    for j in range(d+1):
        for r in range(3):
            add.append([int(t==j and t+i==3)*(int(pred(4,x,y)==r) if a else -int(x%2==r))
                        for (a,t,i),x,y in states])
    return rows[:m]+add+rows[m:], b[:m]+[0]*len(add)+b[m:], m+len(add),states


def profiles(states,marked=False):
    return [[int(a==h and t+i==2 and (x,y)==v and (not marked or t==2))
             for (a,t,i),x,y in states] for h,lst in enumerate((LOW,HIGH)) for v in lst]


def goals(d,states):
    A = profiles(states,d>0)
    if d==2:
        yield A[5],1  # no extra y9
        return
    for j,b in [(0,5),(1,6),(2,2),(6,5),(7,6),(8,7),(10,6),(11,5)]:
        yield A[j],b
    def combine(indices,sign):
        return [sign*sum(col[j] for j in indices) for col in zip(*A)]
    for idx,l,h in [((2,3),4,22),((6,7,8,10,11),5,6)]:
        yield combine(idx,1),h+1
        yield combine(idx,-1),1-l


def candidates():
    for a,b,c,h in product(range(5),range(6),range(2),range(6,22,3)):
        low = (a,b,c,h-c,45-a-b-h,0)
        for n,i,j,k,l in product((5,6),range(5),range(6),range(7),range(6)):
            u = n-i-j-k-l
            if u<0 or u>4:
                continue
            high = (i,j,k,h-j-u,l,u,45-h-i-k-l)
            if min(high)<0:
                continue
            v = sum(x*y for x,y in zip(high,(1,2,22,86,4,8,88)))
            v -= sum(x*y for x,y in zip(low,(1,43,1,22,4,172)))
            if v == 3009:
                yield low+high


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def bound(rows,rhs,m,g,w):
    require(all(type(t) is int for t in w) and all(t>=0 for t in w[m:]))
    return dot(w,rhs)-1024*min(dot(w,col)-SCALE*c for col,c in zip(zip(*rows),g,strict=True))


def check(data):
    for d in (0,2):
        rows,b,m,S = base(d)
        for (g,limit),w in zip(goals(d,S),data['goals'+str(d)],strict=True):
            require(bound(rows,b,m,g,w)<SCALE*limit)
    v = list(candidates())
    print('total',len(v))
    for d in (0,2):
        rows,b,m,S = base(d)
        A = profiles(S)
        B = profiles(S,True)
        for i,w in data['cuts'+str(d)]:
            require(-1<=i<len(A) and (i==-1 or d==2))
            g = [0]*len(S) if i==-1 else B[i]
            u = bound(A+rows,[0]*len(A)+b,m+len(A),g,w)
            limit = 0 if i==-1 else SCALE
            v = [z for z in v if (i>=0 and z[i]==0) or u+dot(w[:len(A)],z)>=limit]
        print('marked',d,'survivors',len(v))
    return v


if __name__ == '__main__':
    for z in check(json.loads(Path(__file__).with_suffix('.json').read_text())):
        print(z[:6],z[6:])
