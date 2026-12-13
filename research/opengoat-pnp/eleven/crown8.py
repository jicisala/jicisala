"""High triples in the eight-red case with three changed pairs."""
from pathlib import Path
from itertools import product, permutations
from functools import lru_cache
import json

import red8 as r
import three8 as t
from red8 import check, dot, odd, MIX
from eight56 import pred


@lru_cache(None)
def first():
    return t.mark(extensions=True)


def system(stage,i=0):
    if stage in ('pair','quartet'):
        P = [(2,6,2,1),(2,1,5,1,2),(2,2,4,3)][i]
        n = [2,3,3][i]
    else:
        P = [(2,6,1,1,1),(2,1,5,1,1,1)][i]
        n = len(P)-3
    C = (1,)*n+(0,)*(len(P)-n)
    A,b,m,V = r.eight56.system(P,C)
    _,_,_,U,T = first()
    idx = [U.index(((s[0],sum(s[1:n]),sum(s[n:])),x,y)) for s,x,y in V]
    K = [[row[j] for j in idx] for row in T]
    if i:
        K.append([int(sum(s)==3 and s[0]==2 and s[1] and y==7) for s,x,y in V])
    if stage in ('pair','quartet'):
        if i<2:
            K.append([int(sum(s)==3 and s[0]==2 and s[n] and y==7) for s,x,y in V])
        if stage=='quartet':
            K.extend([[int(v==w) for v in V] for w in V if w[0]==(2,0,2,0)])
        return A,b,m,V,K
    for j in range(n,len(P)):
        K.extend([[int(sum(s)==3 and s[0]==2 and s[j] and (x,y)==z)
                   for s,x,y in V] for z in MIX])
        K.extend([[int(sum(s)==3 and s[j]==k and dot(s,C)==1+k and (x,y)==z)
                   for s,x,y in V] for k in (0,1) for z in MIX])
    if stage in ('ends','face'):
        K.extend([[int(sum(s)==3 and s[0]==1 and s[1]==0 and s[j]==0 and (x,y)==z)
                   for s,x,y in V] for j in range(n,len(P)) for z in MIX])
        K.append([int(s==(2,0,1,1,0) and (x,y)==(0,7)) for s,x,y in V])
    if stage=='face':
        S = [(2,0,0,1,1),(2,0,1,0,1),(1,0,1,1,1),(2,0,1,1,1)]
        K.extend([[int(v==w) for v in V] for s in S for w in V if w[0]==s])
    return A,b,m,V,K


def columns(rows,blue,i):
    for w in rows:
        v = w[41:47]
        for z in blue:
            if z[:30]!=w[:30]:
                continue
            for p in set(permutations([k for k,m in enumerate(v) for _ in range(m)])):
                if any(z[36+12*j+p[j]]==0 for j in range(3)):
                    continue
                cols = sorted([(p[j],z[30+12*j:42+12*j]) for j in range(3)],
                              key=lambda y:(y[0]!=1,y[0],y[1]))
                yield w[:47]+(1,)*i+sum((r.eight56.unit(k)[:6]+c for k,c in cols),())


def profiles(q):
    p = [q[53+18*j:59+18*j] for j in range(3)]
    check(p[2][2]==8 and q[17]==1)
    for u,v in product(r.sub(p[0],2),r.sub(p[1],2)):
        yield q+u+v+(0,0,2,0,0,0)+(1,)


def states(k):
    return [(x,y) for x in range(k+1) for y in range(12-k) if (x+y)%2]


def R(z):
    return sum(2**x for x in z)//3


def allfaces(q):
    h0,h1,h2 = (q[-19+i*6:-13+i*6] for i in range(3))
    v = q[83:89]
    check(sum(v)==1)
    f = odd(v)
    signs = odd(h0)+odd(h1)
    check(signs<=1)
    p0,p1,p2 = (odd(h0)+f)%3,(odd(h1)+f)%3,(1+signs)%3
    off = 11-45+112-11-dot(v,r.R2)-86-dot(h0,r.R2)-dot(h1,r.R2)-12+43
    def row(p):
        return [z for z in states(4) if pred(4,*z)==p]
    T = {}
    for z in states(5):
        T.setdefault((R(z),pred(5,*z)),[]).append(z)
    for z,t,x,y in product(row(p0),row(p1),row(p2),row(1)):
        if p2==1 and x>y:
            continue
        k = off+R(z)+R(t)+R(x)+R(y)
        j = sum(u[0]%2 for u in (z,t,x,y))%3
        for w in T.get((k,j),[]):
            yield (q+tuple(int(d==z) for d in states(4))
                   +tuple(int(d==t) for d in states(4))
                   +tuple(int(d==x)+int(d==y) for d in states(4))
                   +tuple(int(d==w) for d in states(5)))


def run(W):
    D = [w for w in W if w[4]<6 and w[32]<2 and w[17]+w[19]]
    check(len(D)==85 and all(w[38]+w[42]==2 for w in D))
    Q = []
    for i in range(3):
        Z = [w+((1,1) if i==1 else (2,)) for w in D if w[38]==i]
        Q.append(r.screen('pair'+str(i),system('pair',i),Z))
    check(not Q[2])
    Z = [w+tuple(int(j==k) for j in range(20)) for w in Q[0] for k in range(20)]
    Z = r.screen('quartet',system('quartet'),Z)
    check(all(states(4)[z[-20:].index(1)][1]==7 for z in Z))
    Z = sorted({q[:30] for q in Q[0]+Q[1]})
    B = [v for z in Z for v in r.allocate(z)]
    B = r.mark_blue(B,'individual')
    U = []
    for i in range(2):
        Z = sorted(set(columns(Q[i],B,i)))
        U.append(r.screen('columns'+str(i),system('columns',i),Z))
    Z = [z for q in U[0] for z in profiles(q)]
    Z = r.screen('ends',system('ends'),Z)
    Z = [v for z in Z for v in allfaces(z)]
    check(not r.screen('face',system('face'),Z))
    print('Remaining',len(U[1]),len(set(z[:47] for z in U[1])))
    for z in U[1]:
        check(z[4:11]==(1,1,6,9,1,39,0) and z[19]==1)
        check(z[11:17]==(11,1,27,66,0,3) and z[38]==z[42]==1)
        check(z[24:30] in ((0,0,11,12,0,1),(2,0,14,7,0,1)))
    check(len(U[1])==17 and len({z[:47] for z in U[1]})==6)
    return U[1]


def main():
    r.DATA.update(json.loads(Path(t.__file__).with_suffix('.json').read_bytes()))
    W = t.main()
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    return run(W)


if __name__=='__main__':
    main()
