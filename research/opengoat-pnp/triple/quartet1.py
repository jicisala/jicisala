"""Quartet parity for degree caps (5,b), with b not 2 mod 3."""
import json
from pathlib import Path
from itertools import product
from math import comb, prod

def check(condition):
    if not condition:
        raise ValueError("Quartet certificate failed")


def consistent(M):
    rows = {}
    width = len(M[0])-1
    for v in M:
        w = [x%7 for x in v]
        for i in range(width):
            if not w[i]:
                continue
            if i not in rows:
                q = pow(w[i],-1,7)
                rows[i] = [q*x%7 for x in w]
                break
            q = w[i]
            w = [(x-q*y)%7 for x,y in zip(w,rows[i])]
        else:
            if w[-1]:
                return False
    return True

def redtest(P,t=None,special=None):
    cells = {}
    def key(s):
        if t is None:
            return s
        j = t if t in range(1,7) else 1
        return tuple(sorted(s[:j]))+tuple(sorted(s[j:]))
    for s in product(*(range(p+1) for p in P)):
        cells.setdefault(key(s),[]).append(s)
    U = [j for j in cells if sum(j)<=5]
    M = []
    for s,parts in cells.items():
        k = sum(s)
        C = sum(comb(k,j) for j in range(6))
        E = comb(k,2)-sum(comb(i,2) for i in s)
        H = ((5-2*k)*C-(k%3==1)*E)%3
        z = len(parts)*prod(comb(p,v) for p,v in zip(P,s))
        if H==0:
            rhs = 0
        elif k==0:
            rhs = 3
        elif k==2 and max(s)==1:
            rhs = 6*z
        elif k==2 and t is not None:
            rhs = z*(1 if s.index(2)<t else 4)
        elif k==3 and special is not None and s[:5]==(0,)*5:
            rhs = special
        else:
            continue
        row = []
        for j in U:
            row.append(sum(prod(comb(p-b,a-b) if a>=b else 0 for p,a,b in zip(P,w,j)) for w in parts))
        M.append(row+[rhs])
    check(not consistent(M))
    print('Red blocks',P,t,special,len(M),len(U),'inconsistent')

def choose(s,j):
    return prod(comb(a,b) for a,b in zip(s,j,strict=True))


def small(two):
    if two:
        P = (1,4,1,1,4)
        def sign(s):
            z,r,u,v,l = s
            e = z*r-z*u-r*v+u*v
            return ((-1)**(z+r)+(sum(s) in (2,3))*e)%3
    else:
        P = (5,3,3)
        def sign(s):
            r,u,l = s
            e = comb(u,2)-r*u
            return ((-1)**r+(sum(s) in (2,3))*e)%3
    W = list(product(*(range(t+1) for t in P)))
    def comp(s):
        return tuple(p-t for p,t in zip(P,s))
    V = []
    for s in W:
        k = sum(s)
        if k>5:
            continue
        odd = sum(t for i,t in enumerate(s)
                  if t and sign(s[:i]+(t-1,)+s[i+1:])==2)
        for x in range(k+1):
            if k<=4 and ((-1)**x-sign(s))%3:
                continue
            d = odd if x%2==0 else k-odd
            for y in range((x+5-2*d)%6,12-k,6):
                V.append((s,x,y))
    A,b = [],[]
    for w in W:
        if sum(w)<=5:
            A.append([int(s==w) for s,x,y in V])
            b.append(choose(P,w))

    def values(s,x,y):
        f = 2**x
        g = 2**(sum(s)-x)
        r = (f+2**y)//3
        t = (g-2**(11-sum(s)-y))//3
        return f,g,r*r,r*t,r*f

    table = [(s,comp(s),values(s,x,y),values(comp(s),y,x)) for s,x,y in V]
    def add(j,i):
        A.append([(-1)**sum(s)*(choose(s,j)*a[i]-choose(u,j)*c[i])
                  for s,u,a,c in table])
        b.append(0)

    for j in W:
        for i,d in enumerate((5,6)):
            if sum(j)+d<11:
                add(j,i)
    if two:
        for h in ((1,0,1,0,2),(0,1,0,1,2)):
            A.append([int(x==1 and s==h) for s,x,y in V])
            b.append(h[0]+4*h[1])
        for j in W:
            if sum(j)==0:
                add(j,3)
                add(j,4)
            if sum(j)==1:
                add(j,2)
    return A,b


def dot(u,v):
    return sum(x*y for x,y in zip(u,v,strict=True))


def verify(two,w):
    A,b = small(two)
    check(all(type(i) is int for i in w))
    lo = min(dot(w,col) for col in zip(*A,strict=True))
    c = dot(w,b)
    check(lo>=0 and c<0)
    print('Six blues, red parts',1+int(two),len(A),len(A[0]),lo,c)


if __name__=='__main__':
    redtest((8,2,2,2))
    redtest((5,5,2,2))
    for t in range(8):
        for e in ([4+3*j for j in range(5)] if t==5 else [None]):
            redtest((2,)*7,t,e)
    one,two = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    verify(False,one)
    verify(True,two)
    print('All checks passed.')
