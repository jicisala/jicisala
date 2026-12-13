"""Eight-red rank tests in eleven coordinates, under agreement on pair parity."""
import json
from functools import lru_cache
from itertools import product
from pathlib import Path
from collections import defaultdict

from ranks import PURE, MIX, targets, test, check
from parity import dot, sub, bound
import eight56

R0 = (11,1,22,2,44,4,88)
R2 = (1,43,6,4,3,24)
DATA = {}


def pair_counts():
    eight56.DATA.update(json.loads(Path(eight56.__file__).with_suffix('.json').read_bytes()))
    for q in eight56.allpairs():
        a,b,r,s = q
        if sum(q)>=3 and r+s and a+r:
            yield q


def inventories(q):
    # Rank equations in ranks.py, with 57 pure and 108 mixed triples.
    goal = targets(8,q)
    f,c,t,g = goal
    n = 108
    for v in range(58):
        for b in range((1-v)%3,58-v,3):
            for d in range(58-v-b):
                z = 57-b-d-v
                fp = 57+b+3*d+7*v
                F = f-fp
                G = g-8*z-4*b-2*d-v
                e = 32*fp-12*n+14*F-c
                if e%9:
                    continue
                for B in range((12*n-4*F-G)%7,min(n,(F-n)//3)+1,7):
                    for V in range((2*(e//9)-B)%7,min(n-B,(F-n-3*B)//7)+1,7):
                        X = 2*n+2*B+6*V-F
                        if X<0:
                            continue
                        Y = n-X-B-V
                        if (Y+V)%3:
                            continue
                        u = 32*fp+16*n-14*X-8*B-15*V-c
                        r = -4*n-36*X-6*B-81*V-t
                        if u%63 or r%21:
                            continue
                        u,r = u//63,r//21
                        if (r-u)%3:
                            continue
                        for i in range(b+1):
                            for k in range(max(0,i-(r-u)//3-V),min(v,i-(r-u)//3)+1):
                                h = i-k-(r-u)//3
                                L = i+4*k-h-u
                                if L%2:
                                    continue
                                for j in range(max(0,-L//2),min(d,X-L//2)+1):
                                    l = L//2+j
                                    counts = (z,i,b-i,j,d-j,k,v-k,X-l,l,Y,B,V-h,h)
                                    test(PURE+MIX,counts,goal)
                                    yield q+counts


def system(P,C,divide=False):
    A,b,m,V = eight56.system(P,C)
    K = [[int(sum(s)==2 and x==2-i and y==t and dot(s,C)==i) for s,x,y in V]
         for i in (0,2) for t in (1,7)]
    K += [[int(sum(s)==3 and (x,y)==z) for s,x,y in V] for z in PURE+MIX]
    if divide:
        K += [[int(sum(s)==3 and dot(s,C)==a and (x,y)==z) for s,x,y in V]
              for a,L in [(0,PURE),(1,MIX)] for z in L]
    return A,b,m,V,K


def certificate(key,model,rows):
    return DATA[key]


def screen(key,model,rows):
    A,b,m,V,K = model
    j = len(K)
    L = K+A
    rhs = [0]*j+b
    cost = [0]*len(V)
    initial = len(rows)
    check(all(len(q)==j for q in rows))
    for v in certificate(key,model,rows):
        w = [0]*len(rhs)
        for i,r in v:
            check(type(i) is int and 0<=i<len(rhs) and w[i]==0 and type(r) is int and r!=0)
            w[i] = r
        c = bound(L,rhs,m+j,w,cost)
        nz = [(i,r) for i,r in enumerate(w[:j]) if r]
        rows = [q for q in rows if c+sum(q[i]*r for i,r in nz)>=0]
    print(key,initial,len(rows))
    return rows


def mark(rows,key,i):
    P,C = ((2,6,3),(1,1,0)) if i else ((2,8,1),(0,1,0))
    A,b,m,V,K = system(P,C)
    K += [[int(sum(s)==2 and s[0]==2 and x==2-i and y==t)
           for s,x,y in V] for t in (1,7)]
    def cases(q):
        return [q+(1-r,r) for r in (0,1) if q[i+r]]
    Z = [w for q in rows for w in cases(q)]
    good = set(screen(key,(A,b,m,V,K),Z))
    return [q for q in rows if all(w in good for w in cases(q))]


def blue_pairs(rows,key,divide):
    A,b,m,V,K = system((8,1,1,1),(1,0,0,0),divide)
    K += [[int(sum(s)==2 and s[0]==0 and s[j]==0 and y==t)
           for s,x,y in V] for j in (1,2,3) for t in (1,7)]
    # Index a blue pair by the blue vertex it omits.
    Z = [q+(1,0)*q[0]+(0,1)*q[1]+(0,0)*(3-q[0]-q[1]) for q in rows]
    return [w[:-6] for w in screen(key,(A,b,m,V,K),Z)]


def pair_sum(w):
    a,b,r,s = w[:4]
    return 289-9*a+33*b-3*r+39*s


def odd(z):
    return z[2]+z[4]+z[5]


def minus(u,v):
    return tuple(x-y for x,y in zip(u,v,strict=True))


def divide(w):
    a,b,r,s = w[:4]
    pure,mix = w[4:11],w[11:17]
    target = 8*(pair_sum(w)-115)-30*r+390*s
    for i,n in enumerate(pure):
        if not n:
            continue
        blue = eight56.unit(i)
        need = 3*(dot(pure,R0)-R0[i])+2*dot(mix,R2)-target
        for z in sub(mix,24):
            if odd(z)%3==0 and dot(z,R2)==need:
                yield w+blue+z


@lru_cache(None)
def pool(z,n,p):
    table = defaultdict(list)
    for w in sub(z,n):
        if odd(w)%3==p:
            table[dot(w,R2)].append(w)
    return table


def types(w):
    return (1,)*w[0]+(7,)*w[1]+(5,)*(3-w[0]-w[1])


def allocate(w):
    a,b = w[:2]
    i = w[17:24].index(1)
    p = PURE[i][0]%2
    h,u = w[24:30],minus(w[11:17],w[24:30])
    A,B = pool(h,8,(2-p)%3),pool(u,28,p)
    value = pair_sum(w)-70-45*a+165*b-R0[i]-dot(h,R2)
    labels = types(w)
    D = []
    for y in labels:
        gap = value+{1:45,7:-165,5:0}[y]
        Z = {q+r for weight,col in A.items() if weight+gap in B
             for q in col for r in B[weight+gap]}
        if not Z:
            return
        D.append(Z)
    j = max(range(3),key=lambda k:len(D[k]))
    g,f = [k for k in range(3) if k!=j]
    cols = [None]*3
    for q in sorted(D[g]):
        rest = minus(h+u,q)
        for r in sorted(D[f]):
            z = minus(rest,r)
            if z not in D[j]:
                continue
            cols[g],cols[f],cols[j] = q,r,z
            if all(labels[k]!=labels[k+1] or cols[k]<=cols[k+1] for k in range(2)):
                yield w+sum(cols,())


def column(w,j):
    y = types(w)[j]
    return w[:30]+(int(y==1),int(y==7))+w[30+12*j:42+12*j]


def mark_blue(rows,key):
    A,b,m,V,K = system((8,1,2),(1,0,0),True)
    K += [[int(s==(0,0,2) and y==t) for s,x,y in V] for t in (1,7)]
    K += [[int(s==S and (x,y)==z) for s,x,y in V] for S in ((1,0,2),(2,1,0)) for z in MIX]
    U = sorted({column(w,j) for w in rows for j in range(3)})
    good = set(screen(key,(A,b,m,V,K),U))
    return [w for w in rows if all(column(w,j) in good for j in range(3))]


def main():
    Q = [q for q in pair_counts() if not q[2]*q[3]]
    W = [w for q in Q for w in inventories(q)]
    print('Count vectors and inventories',len(Q),len(W))
    W = screen('totals',system((8,3),(1,0)),W)
    W = mark(W,'blue edge',0)
    W = blue_pairs(W,'blue pairs',False)
    W = [z for w in W for z in divide(w)]
    W = screen('divisions',system((8,3),(1,0),True),W)
    W = blue_pairs(W,'blue divisions',True)
    W = [z for w in W for z in allocate(w)]
    print('Allocations',len(W))
    W = mark_blue(W,'vertex')
    print('Final allocations',len(W))
    for w in W:
        # The first blue vertex z. Both incident blue pairs have
        # only odd extensions to a red vertex.
        check(odd(w[42:48])==odd(w[54:60])==8)
        check(odd(w[36:42])==3)


if __name__=='__main__':
    DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    main()
    print('All checks passed.')
