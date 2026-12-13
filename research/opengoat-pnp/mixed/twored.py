"""Rank-three integer enumeration for two red coordinates on twelve bits."""
from more12 import cube, preliminary, test, certificate, SCALE
from itertools import product
from pathlib import Path
import json

LIMITS = (120,1,16,4,5,25,2, 3,5,90,89,0,2,9, 3,1,10,10,0,2,4)
A,B,tags = cube(5,2,2)
cols = [l for l,(s,x,y) in enumerate(tags) if sum(s)==3]
I = [tags[l][0][2] for l in cols]
X = [tags[l][1] for l in cols]
Y = [tags[l][2] for l in cols]
F = [2**x for x in X]
R = [(2**x+2**y)//3 for x,y in zip(X,Y)]
G = [2**(3-x) for x in X]
Gc = [2**(9-y) for y in Y]
O = [(x-i)%2 for i,x in zip(I,X)]


def dot(X,Y):
    return sum(x*y for x,y in zip(X,Y,strict=True))


def checks():
    yield from preliminary(5,2,2)
    for j,l in enumerate(cols):
        if LIMITS[j] in (10,90,120):
            continue
        yield test(f'count {j}',(A,B,tags),1+LIMITS[j],lambda *w:w==tags[l])
    for label,V,sign,bound in [('G',G,1,1203),('G',G,-1,-1114),
                               ('Gc',Gc,1,8222),('Gc',Gc,-1,-7294)]:
        cost = [0]*len(tags)
        for l,v in zip(cols,V):
            cost[l] = sign*v
        yield label+str(sign),A,B,cost,bound


def ranks():
    # Group BBB counts by their two scalar moments.
    pool = {}
    for tails in product(*(range(t+1) for t in LIMITS[1:7])):
        c = (120-sum(tails),)+tails
        key = (dot(F[:7],c),dot(R[:7],c))
        pool.setdefault(key,[]).append((c,dot(c,O[:7])))
    # Pick all AAB counts except the standard one.
    for w in product(*(range(t+1) for t in LIMITS[14:])):
        if sum(w)!=10 or dot(w,O[14:])%3:
            continue
        rw = dot(w,R[14:])
        # On ABB, fix five counts. Solve the total and the R incidence equation.
        for u,v,l,m,n in product(*(range(LIMITS[j]+1) for j in (7,8,11,12,13))):
            h = 90-u-v-l-m-n
            d = 662-2*rw-dot((u,v,0,h,l,m,n),R[7:14])
            if d%2 or not 0<=d//2<=h or h-d//2>LIMITS[10]:
                continue
            t = (u,v,d//2,h-d//2,l,m,n)
            ot = dot(t,O[7:14])
            if ot%3:
                continue
            key = (515-dot(t+w,F[7:]),1914-rw-dot(t,R[7:14]))
            for c,oc in pool.get(key,()):
                z = c+t+w
                if ot<=3*oc and 1114<dot(z,G)<1203 and 7294<dot(z,Gc)<8222:
                    yield z


def fixed(z):
    extra = [(lambda s,x,y,j=l:(s,x,y)==tags[j],v) for l,v in zip(cols,z)]
    return test('fixed',(A,B,tags),extra=extra)


def patterns(z,base,m):
    active = [j for j in range(base,base+7) if z[j]]
    for counts in product(*(range(min(z[j],m)+1) for j in active)):
        if sum(counts)==m:
            a = [0]*7
            for j,c in zip(active,counts):
                a[j-base] = c
            a = tuple(a)
            yield a,dot(a,O[base:base+7]),dot(a,R[base:base+7])


def stars(z):
    middle = list(patterns(z,7,18))
    outer = list(patterns(z,0,36))
    for a,oa,ra in patterns(z,14,1):
        for t,ot,rt in middle:
            if (ot-2*oa)%3:
                continue
            for c,oc,rc in outer:
                if ot<=2*oc and ra+rt+rc==508:
                    yield c+t+a


def verify(A,B,c,w,limit):
    if certificate(A,B,c,w)>=limit*SCALE:
        raise ValueError("population bound")


if __name__=='__main__':
    D = json.loads(Path(__file__).with_suffix('.json').read_text())
    for name,M,b,c,limit in checks():
        verify(M,b,c,D[name],limit)
    nf = ns = 0
    for z in ranks():
        mode,w = D[str(z)]
        if mode=='fixed':
            _,M,b,c,limit = fixed(z)
            verify(M,b,c,w,limit)
            nf += 1
        elif mode=='stars':
            target = [v*(3-i) for v,i in zip(z,I)]
            if not all(type(x) is int for x in w) or dot(w,target)>=0:
                raise ValueError("invalid vertex weight")
            if any(dot(w,q)<0 for q in stars(z)):
                raise ValueError("negative on an allowed pattern")
            ns += 1
        else:
            raise ValueError(mode)
    print(nf,'excluded by the degree equations and',ns,'by blue vertices')
