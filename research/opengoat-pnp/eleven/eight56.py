"""Integer certificates for pair restrictions when eight of eleven vertices are red."""
from itertools import product
from math import comb, prod
from pathlib import Path
import json

DATA = {}
T0 = ((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8))
T2 = ((0,1),(0,7),(1,4),(2,3),(3,0),(3,6))


def require(v):
    if not v:
        raise ValueError("Invalid pair certificate")


def dot(u,v):
    return sum(x*y for x,y in zip(u,v,strict=True))


def pred(k,x,y):
    r = (x+5-y)//2
    return (k-r if x%2 else r)%3


def vals(k,x,y):
    f,g,fc,gc = 2**x,2**(k-x),2**y,2**(11-k-y)
    return f,(f+fc)//3,g,(g-gc)//3


def system(P,C,keep=lambda s,x,y:True):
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
            if k<=1 and x!=i or k==2 and (x-i)%2:
                continue
            for y in range(min(8,11-k)+1):
                if (x+y)%2==0:
                    continue
                if k<=3 and pred(k,x,y)!=(i if k==2 else i*(3-i) if k==3 else 0):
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
    return F,b,ne,V


def weights(name,model,free,fixed,Z):
    return DATA[name]


def screen(name,model,test,seq,encode):
    F,b,ne,V = model
    fixed = [j for j,t in enumerate(V) if test(*t)]
    free = [j for j,t in enumerate(V) if not test(*t)]
    Z = [encode(q) for q in seq]
    require(all(len(z)==len(fixed) for z in Z))
    live = list(range(len(seq)))
    for vector in weights(name,model,free,fixed,Z):
        w = [0]*len(F)
        for i,v in vector:
            require(type(i) is int and 0<=i<len(w) and type(v) is int)
            w[i] = v
        require(all(t>=0 for t in w[ne:]))
        A = [dot(w,col) for col in zip(*F)]
        cap = dot(w,b)-1024*min(0,min(A[j] for j in free))
        row = [A[j] for j in fixed]
        live = [i for i in live if dot(row,Z[i])<=cap]
    print(name,len(seq),len(live))
    return [seq[i] for i in live]


def split(n,r):
    if r==1:
        yield (n,)
    else:
        for j in range(n+1):
            for v in split(n-j,r-1):
                yield (j,)+v


def unit(j):
    return tuple(int(t==j) for t in range(7))


def allpairs():
    # Counts of BB with y=1,7 and RR with y=1,7 among changed pairs.
    M = system((8,3),(1,0))
    C = [(u,v,r,s) for u,v,r,s in product(range(4),range(4),range(29),range(29))
         if u+v<=3 and r+s<=28]
    return screen("pairs",M,lambda S,x,y:sum(S)==2,C,
                  lambda c:(3-c[0]-c[1],*c[:2],24,*c[2:],28-c[2]-c[3]))


def blue(C):
    # Distinguish all blue vertices. Their three pair types form a sorted list.
    def test(S,x,y):
        return S[0]==0 and sum(S)>=2
    M = system((8,1,1,1),(1,0,0,0),lambda S,x,y:S[0]!=2 or sum(S)!=2 or x==2)
    def encode(q):
        u,v,t = q
        z = [(0,5)]*(3-u-v)+[(2,1)]*u+[(2,7)]*v
        return tuple(int((x,y)==(z[S[1:].index(0)] if sum(S)==2 else T0[t]))
                     for S,x,y in M[-1] if test(S,x,y))
    J = [(a,b,j) for a,b,r,s in C if r+s==0 for j in range(7)]
    require(not screen("blue",M,test,J,encode))


def two_colors(C):
    # A changed red pair and a changed blue pair.
    def keep(S,x,y):
        if sum(S)!=2:
            return True
        i = S[0]+S[1]
        return (x!=i)==(S[0]==2 or S[2]==2)
    M = system((2,6,2,1),(1,1,0,0),keep)
    def test(S,x,y):
        return S[0]==2 and sum(S)==2 or S[2]==2 and sum(S)==2
    def encode(q):
        return tuple(int(y==(1 if q[2 if S[0]==2 else 0] else 7))
                     for S,x,y in M[-1] if test(S,x,y))
    J = [q for q in C if sum(q)==2 and sum(q[:2])==1]
    require(not screen("two colors",M,test,J,encode))


def sole():
    def keep(S,x,y):
        if sum(S)!=2:
            return True
        return (x,y)==(0,7) if S[0]==2 else x==S[0]+S[1]
    M = system((2,6,3),(1,1,0),keep)
    C = [(j,q,r) for q in split(3,6) for r in split(6,7)
         if (q[2]+q[4]+q[5]+r[1]+r[2]+r[5]+r[6])%3==0 for j in range(7)]
    def fixed(S,x,y):
        return sum(S)==3 and (S[0]==2 or S[2]==3)
    D = screen("extensions",M,fixed,C,lambda c:unit(c[0])+c[1]+c[2])
    require(all(q==(0,1,0,0,0,2) for j,q,r in D))

    def marked(S,x,y):
        if sum(S)==3 and S[0]==2 and not S[1]:
            return (x,y)==((0,7) if S[2] else (3,6))
        return keep(S,x,y)
    M = system((2,6,1,2),(1,1,0,0),marked)
    def fixed1(S,x,y):
        return sum(S)==3 and S[:2] in ((0,0),(2,1))
    require(not screen("distinguished blue",M,fixed1,D,lambda c:unit(c[0])+c[2]))


def main():
    C = allpairs()
    require(all(1<=sum(c)<=8 and c[1]+c[3]>=1 for c in C))
    require(all(c==(0,0,0,1) for c in C if sum(c)==1))
    require(all(c==(0,0,1,1) for c in C if sum(c)==2 and c[2]+c[3]==2))
    blue(C)
    two_colors(C)
    sole()


if __name__=='__main__':
    DATA.update(json.loads(Path(__file__).with_suffix('.json').read_text()))
    main()
    print("All checks passed.")
