"""Verify integer bounds and the remaining low-rank inventories."""
import json
import sys
from pathlib import Path
from collections import Counter, defaultdict
from functools import lru_cache
from ranks import PURE, MIX, up_to_two, check

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from flowproof import pred, system, SCALE


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def base(P,C,mode=1):
    A,B,m,V = system(dot(P,C),'custom',(P,C,8),True)
    def keep(s,x,y):
        k,i = sum(s),dot(s,C)
        if k==2:
            return (x-i)%2==0 and (mode!=0 or y!=1) and (mode!=2 or y!=7)
        return k!=3 or pred(k,x,y)==i*(3-i)%3
    mask = [j for j,v in enumerate(V) if keep(*v)]
    return [[row[j] for j in mask] for row in A],B,m,[V[j] for j in mask]


def bound(A,B,m,w,c):
    check(len(w)==len(A) and all(type(x)==int for x in w))
    check(min(w[m:])>=0 and len(c)==len(A[0]))
    z = [-SCALE*x for x in c]
    for a,row in zip(w,A):
        if a:
            for j,t in enumerate(row):
                if t:
                    z[j] += a*t
    return dot(w,B)-1024*min(z)


def bounds(data):
    for (p,mode,limit),w in zip([(2,0,0),(5,0,1),(8,0,3),(5,1,11),(5,2,6)],
                                data,strict=True):
        A,B,m,V = base((p,11-p),(1,0),mode)
        cost = [int(limit!=0 and sum(s)==2 and x!=s[0]) for s,x,y in V]
        num = bound(A,B,m,w,cost)
        print('bound',p,mode,num,'/',SCALE)
        check(num<SCALE*limit)


def project(rows,weights,i):
    P,C = ((5,6),(1,0)) if i<0 else ((2,5-i,4+i),(int(i==2),1,0))
    A,B,m,V = base(P,C)
    K = [[int(sum(s)==2 and x==2-a and y==t and dot(s,C)==a)
          for s,x,y in V] for a in (0,2) for t in (1,7)]
    K += [[int(sum(s)==3 and (x,y)==z) for s,x,y in V] for z in PURE+MIX]
    if i==-2:
        K += [[int(sum(s)==3 and dot(s,C)==a and (x,y)==z)
               for s,x,y in V] for a,L in [(3,PURE),(2,MIX)] for z in L]
    if i>=0:
        K += [[int(sum(s)==2 and s[0]==2 and x==2-i and y==t)
               for s,x,y in V] for t in (1,7)]
    j = len(K)
    L = K+A
    b = [0]*j+B
    costs = [0]*len(V)
    # Precompute sparse coefficients of the varying right sides.
    for w in weights:
        d = bound(L,b,m+j,w,costs)
        nz = [(k,x) for k,x in enumerate(w[:j if i<0 else j-2]) if x]
        if i<0:
            rows = [r for r in rows if d+sum(r[k]*x for k,x in nz)>=0]
        else:
            def good(r):
                h = d+sum(r[k]*x for k,x in nz)
                return (not r[i] or h+w[j-2]>=0) and (not r[i+1] or h+w[j-1]>=0)
            rows = list(filter(good,rows))
    return rows


def sub(z,n):
    if len(z)==1:
        if 0<=n<=z[0]:
            yield (n,)
        return
    for a in range(max(0,n-sum(z[1:])),min(n,z[0])+1):
        for tail in sub(z[1:],n-a):
            yield (a,)+tail


def divisions(r):
    b,c,d,e = r[:4]
    R = 4*10+6*30+11*15-9*b+33*c-3*d+39*e
    target = 5*(2*4*10+6*30-6*d+78*e)+5*(R-345-15*6)
    U = [(2**x+2**y)//3 for x,y in PURE+MIX]
    parity = [x%2 for x,y in MIX]
    if dot(r[11:],parity)%3:
        return
    index = defaultdict(list)
    for z in sub(r[11:],60):
        if dot(z,parity)%3==0:
            index[dot(z,U[7:])].append(z)
    for t in sub(r[4:11],10):
        required = target-dot(r[11:],U[7:])-3*dot(t,U[:7])
        for z in index[required]:
            yield r+t+z


@lru_cache(None)
def splits():
    data = json.loads(Path(__file__).with_name('parity.json').read_bytes())
    bounds(data['bounds'])
    rows = list(up_to_two())
    check(len(rows)==1063)
    for i,n in [(-1,234),(0,98),(2,71)]:
        rows = project(rows,data[str(i)],i)
        print('profile stage',i,len(rows))
        check(len(rows)==n)
    print(Counter(r[:4] for r in rows))
    rows = [z for r in rows for z in divisions(r)]
    check(len(rows)==18066)
    w = json.loads(Path(__file__).with_name('split.json').read_bytes())
    rows = project(rows,w,-2)
    totals = Counter(r[:4] for r in rows)
    print('divisions',totals)
    check(totals=={(0,0,0,0):1,(0,0,2,0):10,(1,0,0,1):5852,(1,1,0,0):224})
    return rows


if __name__=='__main__':
    splits()
