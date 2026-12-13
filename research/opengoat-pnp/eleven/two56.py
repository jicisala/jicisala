"""Eliminate the last two changed pairs at caps (5,6) with eight doubled singletons."""
from itertools import product
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from allred56 import ordinary
from eight56 import T0, T2, system, require, dot, split, unit

DATA = {}
SCALE = 10**15
STATES = (T0,T2,T2,T0)
LAST = ((1,0,0,0,0,0,0),(0,0,23,0,1,0),(0,2,8,73,0,1),(4,3,3,2,1,43,0))


def model(touch=None):
    marked = touch is not None
    P,C = ((2,6,3),(1,1,0)) if marked else ((8,3),(1,0))
    def keep(S,x,y):
        if sum(S)!=2:
            return True
        if S[-1]:
            return x==2-S[-1]
        if not marked:
            return True
        if S[0]==2:
            return y==7
        return x==2 or (y==1 and S[0]==touch)
    rows,b,m,V = system(P,C,keep)
    extra = []
    for Y in ([1] if marked else [1,7]):
        extra.append([int(sum(S)==2 and not S[-1] and y==Y) for S,x,y in V])
    return extra+rows,[1]*len(extra)+b,m+len(extra),V


def data(name,A,b,m,c=None):
    return DATA[name]


def row(A,m,w):
    z = [0]*len(A)
    for i,t in w:
        require(type(i) is int and 0<=i<len(A) and type(t) is int)
        z[i] = t
    require(all(t>=0 for t in z[m:]))
    return z,[dot(z,col) for col in zip(*A)]


def bounds(M):
    A,b,m,V = M
    tests = ((lambda i,x,y:i in (1,2) and x in (0,3),17),
             (lambda i,x,y:y<=1,16),
             (lambda i,x,y:y>=6,15),
             (lambda i,x,y:i in (0,3) and (x,y)!=(3,2),28))
    for j,(test,limit) in enumerate(tests):
        c = [int(sum(S)==3 and test(3-S[-1],x,y)) for S,x,y in V]
        w, = data(str(j),A,[b],m,c)
        z,d = row(A,m,w)
        require(dot(z,b)-1024*min(0,min(a-SCALE*v for a,v in zip(d,c)))<SCALE*limit)


def candidates():
    # Mixed counts in T2 order, plus one-color counts in T0 order.
    for h,i,l,m,_ in split(16,5):
        for j in range(109-h-i-l-m):
            k = 108-h-i-j-l-m
            f = 745-(h+i+2*j+4*k+8*(l+m))
            fc = 2060-(2*h+128*i+16*j+8*k+l+64*m)
            t = -6525-(-120*h+6*i-12*j-30*k-255*l-3*m)
            if t%63 or (32*f-fc)%63:
                continue
            g = (2-8*(h+i)-4*j-2*k-l-m)%7
            for z in ordinary(57,(f,fc,t,g)):
                a,b,c,d,e,v,w = z
                if b+d+h+l<=15 and c+e+w+i+m<=14 and v>=30:
                    yield z,(h,i,j,k,l,m)


def separate(C):
    for same,mixed in C:
        for t,n in enumerate(same):
            if not n:
                continue
            bbb = unit(t)
            aaa = tuple(x-y for x,y in zip(same,bbb))
            need = 3*dot(aaa,(11,1,22,2,44,4,88))+2*dot(mixed,(1,43,6,4,3,24))-2040
            H,I,J,K,L,M = mixed
            for h,i,l,m in product(*(range(x+1) for x in (H,I,L,M))):
                count = 24-h-i-l-m
                r = need-h-43*i-3*l-24*m
                if r%2:
                    continue
                j = r//2-2*count
                k = count-j
                if not (0<=j<=J and 0<=k<=K):
                    continue
                if (h+i+k)%3 or (J-j+L-l+M-m)%3:
                    continue
                abb = (h,i,j,k,l,m)
                aab = tuple(x-y for x,y in zip(mixed,abb))
                yield bbb,abb,aab,aaa


def screen(key,M,C):
    A,b,m,V = M
    extra = [[int(sum(S)==3 and S[-1]==3-i and (x,y)==t) for S,x,y in V]
             for i in range(4) for t in STATES[i]]
    r = len(extra)
    A = extra+A
    B = [list(sum(c,()))+b for c in C]
    for w in data(key,A,B,m+r):
        z,d = row(A,m+r,w)
        limit = 1024*min(0,min(d))-dot(z[r:],b)
        C = [q for q in C if dot(z[:r],sum(q,()))>=limit]
    print(key,len(C))
    return C


def main():
    M = model()
    bounds(M)
    C = list(candidates())
    W = list(separate(C))
    print("Combined and separated triple profiles",len(C),len(W))
    W = screen("unmarked",M,W)
    for i in range(2):
        Z = screen("intersection "+str(i),model(i),W)
        require(all(c==LAST for c in Z))


if __name__=='__main__':
    DATA.update(json.loads(Path(__file__).with_suffix('.json').read_text()))
    main()
    print("All checks passed.")
