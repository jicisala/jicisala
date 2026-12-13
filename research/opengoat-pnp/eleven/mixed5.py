"""Necessary conditions for mixed pair errors with five red and six blue vertices."""
from itertools import product
import json
from math import comb, prod
from pathlib import Path

from eight56 import pred, vals, require, dot, T0, T2

T1 = ((0,3),(1,2),(1,8),(2,5),(3,4))
STATES = T0+T1+T2
COST = (0,34,10,11,30,0,70, 0,0,75,0,0, 15,33,0,0,37,12)
# u = red vertices with three errors, v = red vertices with six errors.
BOUNDS = {(3,0):96, (4,0):129, (5,0):160, (0,3):45, (2,2):98, (4,1):145}
SCALE = 10**15


def classes(u,v):
    # Counts by composition and number of odd pairs.
    w = u+2*v
    m = 3*w
    E = {((2,0),0):10, ((0,2),0):15, ((1,1),0):m, ((1,1),1):30-m}
    T = {((3,0),0):10, ((0,3),0):20,
         ((2,1),0):3*w, ((2,1),1):6*w, ((2,1),2):10*(6-w)+w,
         ((1,2),0):3*u+15*v, ((1,2),1):9*u, ((1,2),2):15*(5-u-v)+3*u}
    return E,{tag:n for tag,n in T.items() if n}


def blocks(u,v):
    if v!=3:
        E,T = classes(u,v)
        return (5,6),(1,0),E,T

    # Split off the three reds adjacent to every blue in the error graph.
    P = (3,2,6)
    E,T = {},{}
    for S in product(*(range(k+1) for k in P)):
        if sum(S) in (2,3):
            num = prod(comb(k,t) for k,t in zip(P,S))
            (E if sum(S)==2 else T)[S,S[1]*S[2]] = num
    return P,(1,1,0),E,T


def model(u,v):
    P,C,E,T = blocks(u,v)
    def keep(S,x,y):
        if sum(S)==2:
            i = dot(C,S)
            return (i==1 or i==x) and E.get((S,x%2),0)
        if sum(S)==3:
            return T.get((S,pred(3,x,y)),0)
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
                if k<=2 and pred(k,x,y)!=(i if k==2 else 0):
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
    for (S,a),t in sorted(list(E.items())+list(T.items())):
        F.append([int(J==S and a==(x%2 if sum(S)==2 else pred(3,x,y))) for J,x,y in V])
        b.append(t)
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
    c = [COST[STATES.index((x,y))] if sum(S)==3 else 0 for S,x,y in V]
    return F,b,ne,c


def certify(u,v,weights):
    M,b,n,c = model(u,v)
    z = [0]*len(b)
    for i,w in weights:
        require(type(i) is int and 0<=i<len(b) and type(w) is int)
        z[i] = w
    require(all(w>=0 for w in z[n:]))
    slack = min(dot(z,col)-SCALE*g for col,g in zip(zip(*M),c,strict=True))
    require(dot(z,b)-1024*min(0,slack)<SCALE*(BOUNDS[u,v]+1))


def extras(total):
    # All possible counts for the ten positive-cost states.
    idx = [i for i,c in enumerate(COST) if c]
    z = [0]*len(COST)
    def run(j,v):
        if j==len(idx):
            yield tuple(z)
            return
        i = idx[j]
        for x in range(v//COST[i]+1):
            z[i] = x
            yield from run(j+1,v-COST[i]*x)
    return run(0,total)


def populations(red3,red6):
    _,T = classes(red3,red6)
    m = 3*(red3+2*red6)
    a,b,c = [sum(n for (S,h),n in T.items() if h==j) for j in range(3)]
    for z in extras(BOUNDS[red3,red6]):
        u,v,w = a-sum(z[:7]),b-sum(z[7:12]),c-sum(z[12:])
        if min(u,v,w)<0:
            continue
        F,H,G,J,O = [dot(z,col) for col in zip(*[
            (2**x,2**y,2**(3-x),2**(8-y),x%2) for x,y in STATES])]
        for t in range(m+1):
            f,g = 2*m-3*t,3*t-m
            A = 490+14*f-F-u-v-2*w
            B = 2360+49*f-H-32*u-8*v-16*w
            C = -1110-25*g-(G-J)//3+8*v+4*w
            if (4*A+B)%36:
                continue
            d = (4*A+B)//36
            if not 0<=d<=v or (24*d-C-3*A)%9:
                continue
            e = (24*d-C-3*A)//9
            if not 0<=e<=v:
                continue
            y = A-e-7*d
            if (2*(O+e+d+w-85)-y)%3:
                continue
            if (8*u+8*v-4*e-7*d+4*w-y+G-2-8*g)%7:
                continue
            for k in range(max(0,e+d-v),min(d,e)+1):
                for r in range(max(0,(y+5*k-2*w+6)//7),min(u,(y+5*k)//7)+1):
                    if (y+5*k-7*r)%2:
                        continue
                    q = (y+5*k-7*r)//2
                    counts = (u-r,0,0,0,0,r,0, v-e-d+k,e-k,0,k,d-k, 0,0,w-q,q,0,0)
                    full = tuple(a+b for a,b in zip(counts,z,strict=True))
                    # Each odd pair is contained in 2 modulo 3 odd triples.
                    if sum(p*(x%2)*pred(3,x,y) for p,(x,y) in zip(full,STATES,strict=True))%3==0:
                        yield t,full


def main():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for u,v in BOUNDS:
        certify(u,v,data[f'{u} {v}'])
        W = list(populations(u,v))
        if not W:
            print((u,v),'excluded')
            continue
        t = sorted(set(n for n,z in W))
        low = min(sum(a for a,b in zip(z,COST) if b) for n,z in W)
        print((u,v),len(W),'profiles, minimum exceptions',low,'possible t',t)
        require(v!=3 and min(t)>=2 and max(t)<=3*(u+2*v)-3 and low>=2)
    print('All checks passed.')


if __name__=='__main__':
    main()
