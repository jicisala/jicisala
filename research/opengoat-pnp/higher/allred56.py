"""Exact checks for eleven doubled singletons and uniform complementary singletons."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from math import comb, prod
from pathlib import Path

N = 11
Q = 10**14
DATA = {}
T0 = ((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8))
T1 = ((0,3),(1,2),(1,8),(2,5),(3,4))


def check(ok):
    if not ok:
        raise ValueError("all-red check failed")


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def R(pair):
    x,y = pair
    return (2**x+2**y)//3


R0 = tuple(map(R,T0))
R1 = tuple(map(R,T1))


def values(k,x,y):
    return (2**x,2**y,2**(k-x)-2**(11-k-y),2**(k-x),2**(11-k-y))


def moments(k,choices,z):
    return tuple(dot(c,z) for c in zip(*(values(k,*e) for e in choices)))


def system(mark,h,graph=None,uniform=True):
    """The graph is 'empty', 'clique' or None. A clique uses exactly the marks."""
    states = []
    rows,b = [],[]
    for k in range(6):
        for i in range(max(0,k-(11-mark)),min(k,mark)+1):
            for x in range(k+1):
                if k==1 and x!=1:
                    continue
                for y in range(12-k):
                    if (x+y)%2==0:
                        continue
                    if k==0 and y!=h:
                        continue
                    if k==1 and (y%6!=4 or (uniform and y!=h-1)):
                        continue
                    if k==2 and (y-x-5+2*(0 if x%2 else 2))%6:
                        continue
                    if graph:
                        if k==2 and (x==1)!=(graph=='clique' and i==2):
                            continue
                        if k==3:
                            j = comb(i,2) if graph=='clique' else 0
                            if (y-x-5+2*(3-j if x%2 else j))%6:
                                continue
                    states.append((k,i,x,y))
    for k,i in sorted({t[:2] for t in states}):
        rows.append([int(t[:2]==(k,i)) for t in states])
        b.append(comb(mark,i)*comb(11-mark,k-i))
    for r,s,u,v in product(range(3),repeat=4):
        d = 5*r+4*s+6*u+5*v
        if not 0<d<11:
            continue
        F,C = [],[]
        for k,i,x,y in states:
            f,fc,t,g,gc = values(k,x,y)
            a = (f+fc)//3
            F.append((-1)**k*f**r*a**s*g**u*(t//3)**v)
            C.append((-1)**(11-k)*fc**r*a**s*gc**u*(-t//3)**v)
        for l in range(min(mark,10-d)+1):
            for m in range(min(11-mark,10-d-l)+1):
                row = [comb(i,l)*comb(k-i,m)*z + comb(mark-i,l)*comb(11-mark-k+i,m)*w
                       for (k,i,x,y),z,w in zip(states,F,C)]
                if any(row):
                    rows.append(row)
                    b.append(0)
    return rows,b,states


def weights(key,M,B,c,limit):
    return DATA[key]


def surviving(key,M,B,c,limit):
    """Return indices whose upper bound has not dropped strictly below limit."""
    if not B:
        return []
    keep = list(range(len(B)))
    for w in weights(key,M,B,c,limit):
        check(len(w)==len(M) and all(type(t) is int for t in w))
        slack = min(0,min(dot(w,col)-Q*t for col,t in zip(zip(*M),c,strict=True)))
        keep = [j for j in keep if dot(w,B[j])-1024*slack>=Q*limit]
    return keep


def bound(key,model,cost,limit):
    A,b,V = model
    check(not surviving(key,A,[b],[int(cost(*t)) for t in V],limit))


def exclude(key,model,columns,known,candidates):
    """Fix every count indexed by columns. Each candidate supplies these counts."""
    A,b,V = model
    fixed = [j for j,t in enumerate(V) if columns(*t)]
    free = [j for j,t in enumerate(V) if not columns(*t)]
    M = [[row[j] for j in free] for row in A]
    L = [[row[j] for j in fixed] for row in A]
    seq = list(candidates)
    B = [[v-dot(row,z) for row,v in zip(L,b)] for z in map(known,seq)]
    ids = surviving(key,M,B,[0]*len(free),0)
    return [seq[j] for j in ids]


def initial():
    for h in (5,11):
        key = str(h)
        model = system(0,h,uniform=False)
        target = 2 if h==5 else 1
        bound(key+' singles',model,lambda k,i,x,y:k==1 and y!=h-1,target)
        model = system(0,h)
        bound(key+' odd',model,lambda k,i,x,y:k==2 and x==1,9)
    bound('11 clique',system(4,11,'clique'),lambda *args:0,0)


def pair_counts(h,clique):
    t = 4 if clique else 0
    model = system(t,h,'clique' if clique else 'empty')
    pairs = [w for w in model[2] if w[0]==2]
    key = str(h)+('K' if clique else 'E')
    if clique:
        caps = (2,0,21,0, 2,0,28,0, 0,6)
    elif h==5:
        caps = (2,3,55,0)
    else:
        caps = (5,7,2,48)
        bound('11E lower',model,lambda k,i,x,y:-int(k==2 and y==9),-46)
    check(len(caps)==len(pairs))
    for j,((k,i,x,y),cap) in enumerate(zip(pairs,caps)):
        if cap<comb(t,i)*comb(11-t,2-i):
            bound(key+' cap '+str(j),model,lambda *w:w==pairs[j],cap+1)

    def candidates():
        for z in product(*(range(c+1) for c in caps)):
            if not clique and h==11 and z[3]<47:
                continue
            if sum(z)!=55:
                continue
            if clique and (sum(z[:4])!=21 or sum(z[4:8])!=28):
                continue
            yield z

    Z = exclude(key+' pairs',model,lambda k,*r:k==2,lambda z:z,candidates())
    print(key,'pair populations',len(Z))
    return model,Z


def interpolate(d):
    v = sum(Fraction(w*165,comb(11,k))*
            prod(Fraction(3-j,k-j) for j in d if j!=k) for k,w in d.items())
    check(v.denominator==1)
    return int(v)


def targets(h,model,z):
    E = [w[2:] for w in model[2] if w[0]==2]
    start = [values(0,0,h),tuple(11*u for u in values(1,1,h-1)),moments(2,E,z)]
    vals = []
    for a in range(3):
        d = {k:w[a] for k,w in enumerate(start)}
        d.update({11-k:w[1-a] if a<2 else -w[2] for k,w in enumerate(start)})
        vals.append(interpolate(d))
    # Rank polynomial U of G is K times a polynomial of degree at most five mod 7.
    K = (1,7,20,30,25,11,2)
    v = [0]*6
    for k,w in enumerate(start):
        v[k] = (w[3]-sum(K[k-j]*v[j] for j in range(k)))%7
        v[5-k] = 4*(w[4]-sum(K[6-k+j]*v[5-j] for j in range(k)))%7
    return tuple(vals)+(dot(K[:4],v[3::-1])%7,)


def ordinary(n,vals):
    f,fc,t,g = vals
    if (32*f-fc)%63 or t%63:
        return
    s,m = (32*f-fc)//63,-t//63
    if (m-s)%3 or min(s,m)<0:
        return
    for v in range(min(n,m,s//4)+1):
        b = v+(m-s)//3
        if b<0 or (s-b-4*v)%2:
            continue
        d = (s-b-4*v)//2
        if d<0:
            continue
        L = f-n-b-3*d-7*v
        for e in range(L//3+1):
            for w in range((L-3*e)//7+1):
                c = L-3*e-7*w
                a = n-(b+c+d+e+v+w)
                z = (a,b,c,d,e,v,w)
                if a>=0 and (dot(z,(8,4,4,2,2,1,1))-g)%7==0:
                    yield z


def no_edges(h):
    model,Z = pair_counts(h,False)
    seq = ((z,t) for z in Z for t in ordinary(165,targets(h,model,z)))
    W = exclude(str(h)+'E triples',model,lambda k,*r:k in (2,3),lambda q:q[0]+q[1],seq)
    print(h,'no odd pairs, triple populations',len(W))
    for z,t in W:
        check(h==5 and z==(2,2,51,0))
        test_stars(t)


def even(t):
    return t[0]+t[3]+t[4]


def star_options(t):
    for a,b in product(range(3),repeat=2):
        r = 237-15*a+195*b
        for u in product(*(range(t[j]+1) for j in (0,1,2,3,4,6))):
            q = u[:5]+(45-sum(u),)+u[5:]
            if not 0<=q[5]<=t[5] or dot(q,R0)!=r:
                continue
            if even(q)%3 or even(q)==3:
                continue
            yield (a,b)+q


def majorized(degs,count):
    d = sorted(degs,reverse=True)
    for t in range(1,11):
        n = count
        upper = 0
        for j in (3,2,1):
            v = min(n,comb(t,j)*comb(11-t,3-j))
            n -= v
            upper += j*v
        if sum(d[:t])>upper:
            return False
    return True


def multisets(W,t):
    check(all(w[1]<=1 for w in W))
    low = [w for w in W if not w[1]]
    high = [w for w in W if w[1]]
    target = (4,4)+tuple(3*v for v in t)
    pool = {}
    for V in combinations_with_replacement(low,7):
        d = tuple(v-sum(q) for v,q in zip(target,zip(*V)))
        if min(d)>=0:
            pool.setdefault(d,[]).append(V)
    for V in combinations_with_replacement(high,4):
        for L in pool.get(tuple(map(sum,zip(*V))),()):
            allstars = V+L
            if all(majorized(q,c) for q,c in zip(list(zip(*allstars))[2:],t)):
                degs = tuple(sorted(even(w[2:]) for w in allstars))
                if majorized(degs,even(t)):
                    yield degs


def parts(n,h):
    if not n:
        yield ()
    for v in range(min(n,h),0,-1):
        for w in parts(n-v,v):
            yield (v,)+w


@lru_cache(None)
def impossible(degs):
    m = degs.count(6)
    D = tuple(d for d in degs if d!=6)
    q = len(D)
    pairs = list(combinations(range(q),2))
    triples = list(combinations(range(q),3))
    for sizes in parts(m,5):
        left = sum(degs)//3-sum(10-comb(5-c,3) for c in sizes)
        if not 0<=left<=len(triples):
            continue
        for W in product(*(combinations(range(q),5-c) for c in sizes)):
            if any(sizes[j]==sizes[j-1] and W[j]<W[j-1] for j in range(1,len(W))):
                continue
            if any(D[j]==D[j-1] and tuple(j in w for w in W)>tuple(j-1 in w for w in W)
                   for j in range(1,q)):
                continue
            d = [D[i]-sum(6-comb(4-c,2) for c,w in zip(sizes,W) if i in w)
                 for i in range(q)]
            if d and (min(d)<0 or max(d)>min(left,comb(q-1,2))):
                continue
            P = {(i,j):sum(c for c,w in zip(sizes,W) if i in w and j in w) for i,j in pairs}
            if any((-v)%3>min(d[i],d[j]) for (i,j),v in P.items()):
                continue

            def fill(i):
                if i==q:
                    return True
                options = [z for z in triples if z[0]==i and d[z[1]] and d[z[2]]]
                for V in combinations(options,d[i]):
                    if any((P[i,j]+sum(j in z for z in V))%3 for j in range(i+1,q)):
                        continue
                    for _,u,v in V:
                        d[u]-=1
                        d[v]-=1
                        P[u,v]+=1
                    if min(d)>=0 and fill(i+1):
                        return True
                    for _,u,v in V:
                        d[u]+=1
                        d[v]+=1
                        P[u,v]-=1
                return False
            if fill(0):
                return False
    return True


def test_stars(t):
    model = system(1,5,'empty')
    z = (2,2,51,0)
    def fixed(w):
        a,b = w[:2]
        p = (a,b,10-a-b,0)
        q = w[2:]
        return tuple(x-y for x,y in zip(z,p))+p+tuple(x-y for x,y in zip(t,q))+q
    W = exclude('stars '+str(t),model,lambda k,*r:k in (2,3),fixed,star_options(t))
    D = set(multisets(W,t))
    print(t,'stars',len(W),'degree lists',len(D))
    check(all(impossible(d) for d in D))


def compositions(n,m):
    if n==1:
        yield (m,)
    else:
        for j in range(m+1):
            for w in compositions(n-1,m-j):
                yield (j,)+w


def clique_candidates(model,Z):
    for z in Z:
        vals = targets(5,model,z)
        for a,b,c,d in product(range(9),range(13),range(2,7),range(23)):
            m2 = (a,b,c,d,42-a-b-c-d)
            if m2[-1]<18 or (a+d)%3:
                continue
            f,fc,t,g = (x-y for x,y in zip(vals,moments(3,T1,m2)))
            if (32*f-fc)%63 or t%63:
                continue
            yield z,m2


def complete(model,Z):
    for z,m2,m3 in Z:
        vals = targets(5,model,z)
        target = tuple(x-y for x,y in zip(vals,moments(3,T1,m2)))
        r = 4*(-255+220+108-3*(z[0]+z[4]))+5*(4*(3*22+7*4)-3*z[4])
        r -= 2*dot(R1,m2)+3*dot(R0,m3)
        for v in ordinary(123,target):
            t = tuple(x-y for x,y in zip(v,m3))
            if min(t)<0:
                continue
            for u in product(*(range(min(35,t[j])+1) for j in (0,1,2,3,4,6))):
                m0 = u[:5]+(35-sum(u),)+u[5:]
                if not 0<=m0[5]<=t[5]:
                    continue
                m1 = tuple(x-y for x,y in zip(t,m0))
                if dot(R0,m1)!=r or even(m1)%3:
                    continue
                yield z,m0,m1,m2,m3


def clique():
    model,Z = pair_counts(5,True)
    for j,limit in enumerate((9,13,7,23)):
        bound('K triple '+str(j),model,
              lambda k,i,x,y:k==3 and i==2 and (x,y)==T1[j],limit)
    for j,limit in ((2,-1),(4,-17)):
        bound('K min '+str(j),model,
              lambda k,i,x,y:-int(k==3 and i==2 and (x,y)==T1[j]),limit)

    U = exclude('K two',model,lambda k,i,x,y:k==2 or (k==3 and i==2),
                lambda v:v[0]+v[1],clique_candidates(model,Z))
    V = exclude('K three',model,lambda k,i,x,y:k==2 or (k==3 and i>=2),
                lambda v:sum(v,()),((z,m2,m3) for z,m2 in U for m3 in compositions(7,4)))
    W = exclude('K four',model,lambda k,i,x,y:k in (2,3),lambda v:sum(v,()),complete(model,V))
    print('Clique counts',len(U),len(V),len(W))
    for z,m0,m1,m2,m3 in W:
        a,b,c,d = even(m0),even(m1),m2[0]+m2[3],even(m3)
        check(c==3)
        if 3*d+c<12 or (d==4 and b<6) or (d==3 and b==0):
            continue
        check(a==2 and 3*a+b<15)


def main():
    initial()
    no_edges(11)
    no_edges(5)
    clique()


if __name__=='__main__':
    DATA.update(json.loads(Path(__file__).with_suffix('.json').read_text()))
    main()
    print('All checks passed.')
