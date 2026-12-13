"""Same-color restrictions from integer pair and triple inventories."""
from collections import defaultdict
from itertools import product
import json
from pathlib import Path
from parity import base, dot, bound, splits, sub
from ranks import PURE, MIX, check


def matrix(P,C):
    A,B,m,V = base(P,C)
    K = [[int(sum(s)==2 and x==2-a and y==t and dot(s,C)==a)
          for s,x,y in V] for a in (0,2) for t in (1,7)]
    K += [[int(sum(s)==3 and (x,y)==z) for s,x,y in V] for z in PURE+MIX]
    K += [[int(sum(s)==3 and dot(s,C)==a and (x,y)==z)
           for s,x,y in V] for a,L in [(3,PURE),(2,MIX)] for z in L]
    return A,B,m,V,K


def marked(P,C,i,marks):
    A,B,m,V,K = matrix(P,C)
    for a,b in marks:
        def inc(s):
            return s[a]==2 if a==b else s[a]>=1 and s[b]>=1
        K += [[int(sum(s)==2 and inc(s) and x==2-i and y==t)
               for s,x,y in V] for t in (1,7)]
        K += [[int(sum(s)==3 and inc(s) and (x,y)==u)
               for s,x,y in V] for u in PURE+MIX]
    return A,B,m,V,K


def screen(rows,model,key,data,expected):
    A,B,m,V,K = model
    j = len(K)
    L = K+A
    b = [0]*j+B
    c = [0]*len(V)
    check(all(len(r)==j for r in rows))
    count = len(rows)
    for w in data[key]:
        d = bound(L,b,m+j,w,c)
        nz = [(k,a) for k,a in enumerate(w[:j]) if a]
        rows = [r for r in rows if d+sum(r[k]*a for k,a in nz)>=0]
    print(key,count,len(rows))
    check((count,len(rows))==expected)
    return rows


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))


def stars(q,i):
    pure = q[17:24] if i else minus(q[4:11],q[17:24])
    mix = q[24:30] if i else minus(q[11:17],q[24:30])
    odd = [x%2 for x,y in PURE+MIX]
    for a in sub(pure,3 if i else 4):
        for b in sub(mix,6 if i else 5):
            if (dot(odd,a+b)-(0 if i else 2))%3==0:
                yield a+b


def join(first,i,shared):
    store = defaultdict(lambda: [[],[]])
    for r in first:
        store[r[:30]][r[31]].append(r[30:])
    for q,(a,b) in store.items():
        available = q[17:] if i else minus(q[4:17],q[17:])
        for x,y in product(a,a if i else b):
            if i and x>y:
                continue
            t,u = x[2:],y[2:]
            excess = [max(0,g+h-k) for g,h,k in zip(t,u,available)]
            if shared:
                if sum(excess)>1 or any(excess[7:]):
                    continue
                if not any(j and k for j,k in zip(t[:7],u[:7])):
                    continue
            elif any(excess):
                continue
            yield q+x+y


def verify():
    data = json.loads(Path(__file__).with_name('same.json').read_bytes())
    Z = splits()
    for i in (2,0):
        Q = [q for q in Z if q[2]==2] if i else [q for q in Z if q[1]==1 and q[10]==q[23]]
        check(len(Q)==(10 if i else 62))
        P,C = (2,5-i,4+i),(int(i==2),1,0)
        marks = [(1,0)] if i else [(1,0),(0,1)]
        rows = [q+a+s for q in Q for a in marks for s in stars(q,i)]
        first = screen(rows,marked(P,C,i,[(0,0)]),'stage2' if i else 'bbpure',
                       data,(551,80) if i else (68154,132))
        n = 5 if i else 6
        for h in ([1] if i else [0,1]):
            P = (1,1,1,n-3,11-n) if h else (2,2,n-4,11-n)
            C = (int(i==2),)*(len(P)-1)+(int(i==0),)
            marks = [(0,1),(0,2)] if h else [(0,0),(1,1)]
            model = marked(P,C,i,marks)
            expected = (500,0) if i else ((42,1) if h else (27,0))
            rows = screen(list(join(first,i,h)),model,
                          'joint21' if i else 'bbjoint0'+str(h),data,expected)
            for r in rows:
                # Every red vertex belongs to one of the five (0,1)
                # extensions of the blue pair with y=1.
                check(not i and h and r[39]==5 and r[11]==5 and r[22]==10)
                odd = [int((2**x+2**y)//3%2) for x,y in PURE+MIX]
                check(dot(odd,r[17:30])==0 and dot(odd[7:],r[11:17])==6)
                # Of six mixed odd R-values only one is left to make
                # the five required red incidences even. It covers at most two reds.
    A,B,m,V,K = matrix((3,3,5),(0,0,1))
    K.append([int(sum(s)==3 and s[0]==3 and (x,y)==(3,8)) for s,x,y in V])
    K += [[int(sum(s)==2 and s[0]==r and x==2 and y==t)
           for s,x,y in V] for t in (1,7) for r in range(3)]
    unit = [(1,0,0),(0,1,0),(0,0,1)]
    rows = [q+(1,)+u+v for q in Z if q[1]==1 and q[10]>q[23]
            for u,v in product(unit,repeat=2)]
    rows = screen(rows,(A,B,m,V,K),'exbb',data,(1458,125))
    check(all(r[10]==1 and r[23]==0 and r[-1]==1 for r in rows))
    print('All same-color checks passed.')


if __name__=='__main__':
    verify()
