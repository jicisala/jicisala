"""Incident triples of the selected red."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json

import crown8
import fork8
import red8 as r
from red8 import dot, sub, odd, check, minus, PURE, MIX, R0, R2


def stars(q):
    A = minus(crown8.t.lists(q)[0],q[34:41])
    H = [q[j:j+6] for j in (54,72,90)]
    C = [q[j:j+6] for j in (60,78,96)]
    E = [q[j:j+6] for j in (48,66,84)]
    cap = [(2*odd(C[j])+sum(odd(H[k]) for k in range(3) if k!=j)-16)//3
           for j in range(3)]
    options = [tuple(z for z,x in enumerate(v) if x and z!=5) for v in H]
    pmax = sum(v[5] for v in C)-sum(v[5] for v in E)
    check(pmax in (0,1))
    for h in product(*options):
        O = [MIX[k][0]%2 for k in h]
        n = sum(O)
        for B in product(*(range(min(2,c)+1) for c in cap)):
            L = tuple(2-n+O[j]+3*k for j,k in enumerate(B))
            if any(w>min(odd(C[j])-odd(E[j]),7) for j,w in enumerate(L)):
                continue
            for p in range(1+pmax):
                z = sum(R2[j] for j in h)+44+84+2*sum(L)+18*p-207+15*q[-1]
                for a in sub(A,20):
                    if (a[1]+a[2]+a[5]+a[6]-n)%3:
                        continue
                    x,b = divmod(dot(a,R0)+z,3)
                    if b or x<0 or x>sum(min(C[j][0],7-L[j]) for j in range(3)):
                        continue
                    units = tuple(r.eight56.unit(j)[:6] for j in h)
                    yield q[:102]+q[-1:]+sum(units,())+a+(x,)+L+(p,)


def shorten(v):
    h = tuple(x+y for x,y in zip(v[109:115],v[115:121]))
    return v[:66]+v[102:109]+h+v[121:130]+(v[130]+v[131],v[132])


@lru_cache(None)
def base():
    A,b,m,V = r.eight56.system((2,1,5,1,2),(1,1,1,0,0))
    _,_,_,U,T = crown8.system('columns',1)
    h = {v:j for j,v in enumerate(U)}
    I = [h[((*s[:4],min(s[4],1),max(s[4]-1,0)),x,y)] for s,x,y in V]
    K = [[row[j] for j in I] for row in T[:66]]
    K.append([int(s[1]==1 and sum(s)==2 and (x,y)==(0,1)) for s,x,y in V])
    K += [[int(s[1] and sum(s)==3 and sum(s[3:])==2 and s[3]==a and (x,y)==z)
           for s,x,y in V] for a in (0,1) for z in MIX]
    K += [[int(s[1] and sum(s)==3 and s[0]<2 and sum(s[3:])==0 and (x,y)==z)
           for s,x,y in V] for z in PURE]
    K.append([int(s[1] and sum(s)==3 and sum(s[3:])==1 and (x,y)==(0,1)) for s,x,y in V])
    K += [[int(s[1] and sum(s)==3 and sum(s[3:])==1 and s[3]==a and x%2)
           for s,x,y in V] for a in (1,0)]
    K.append([int(s[1] and sum(s)==3 and sum(s[3:])==1 and (x,y)==(3,6)) for s,x,y in V])
    return A,b,m,V,K


def mark(i):
    if i:
        P,G,pair = (1,1,1,5,1,2),((0,1),(2,),(3,),(4,),(5,)),(0,2)
    else:
        P,G,pair = (2,1,1,4,1,2),((0,),(1,),(2,3),(4,),(5,)),(1,2)
    A,b,m,V = r.eight56.system(P,(1,1,1,1,0,0))
    _,_,_,U,T = base()
    h = {v:j for j,v in enumerate(U)}
    I = [h[(tuple(sum(s[j] for j in g) for g in G),x,y)] for s,x,y in V]
    K = [[row[j] for j in I] for row in T]
    K.append([int(sum(s)==2 and s[pair[0]] and s[pair[1]] and (x,y)==(0,1)) for s,x,y in V])
    return A,b,m,V,K


def full():
    A,b,m,V,K = crown8.system('columns',1)
    K.append([int(s[1]==1 and sum(s)==2 and (x,y)==(0,1)) for s,x,y in V])
    K += [[int(s[1] and sum(s)==3 and sum(s[3:])==2 and s[j]==0 and (x,y)==z)
           for s,x,y in V] for j in (3,4,5) for z in MIX]
    K += [[int(s[1] and sum(s)==3 and s[0]<2 and sum(s[3:])==0 and (x,y)==z)
           for s,x,y in V] for z in PURE]
    K.append([int(s[1] and sum(s)==3 and sum(s[3:])==1 and (x,y)==(0,1)) for s,x,y in V])
    K += [[int(s[1] and sum(s)==3 and sum(s[3:])==1 and s[j] and x%2)
           for s,x,y in V] for j in (3,4,5)]
    K.append([int(s[1] and sum(s)==3 and sum(s[3:])==1 and (x,y)==(3,6)) for s,x,y in V])
    return A,b,m,V,K


def quartet():
    A,b,m,V = r.eight56.system((2,1,5,1,2),(1,1,1,0,0))
    _,_,_,U,T = crown8.first()
    I = [U.index(((a,h+j,k+l),x,y)) for (a,h,j,k,l),x,y in V]
    K = [[row[j] for j in I] for row in T]
    for pos in (1,3):
        K.append([int(s[0]==2 and s[pos] and sum(s)==3 and y==7) for s,x,y in V])
    K += [[int(v==w) for v in V] for w in V if w[0]==(2,1,0,1,0)]
    return A,b,m,V,K


def extra(last):
    if last:
        A,b,m,V,K = full()
    else:
        A,b,m,V,K = fork8.single()
    K += [[int(s==(1,1,0,1,0,0) and (x,y)==z) for s,x,y in V] for z in MIX]
    K += [[int(s==(2,1,0,1,0,0) and (x,y)==z) for s,x,y in V] for z in crown8.states(4)]
    if last:
        K += [[int(sum(s)==3 and s[1] and s[j] and sum(s[3:])==1 and (x,y)==(0,1))
               for s,x,y in V] for j in (3,4,5)]
    return A,b,m,V,K


def corners(X):
    V = sorted({q[:47]+(1,1)+tuple(int(z==t) for t in crown8.states(4))
                for q in X for z in crown8.states(4)})
    V = r.screen('quartet',quartet(),V)
    rows = []
    for q in X:
        for v in V:
            if v[:47]!=q[:47]:
                continue
            st = crown8.states(4)[v[-20:].index(1)]
            for h in sub(minus(q[60:66],q[48:54]),2):
                if crown8.pred(4,*st)==odd(h):
                    rows.append((q,h+v[-20:]))
    def small(q,h):
        return q[:102]+q[103:121]+h
    ok = set(r.screen('short',extra(False),sorted({small(q,h) for q,h in rows})))
    D = []
    for q,h in rows:
        if small(q,h) not in ok:
            continue
        L = q[129:132]
        if odd(h[:6])>L[0]:
            continue
        lim = tuple(min(q[60+18*j],7-L[j]) for j in range(3))
        for d in sub(lim,q[128]):
            if 0<=d[0]-h[0]<=5-L[0]+odd(h[:6]):
                D.append(q+h+d)
    check(not r.screen('last',extra(True),D))


def run(Q):
    X = sorted({v for q in Q for v in stars(q)})
    B = r.screen('base',base(),sorted({shorten(v) for v in X}))
    keep = set()
    for i in (0,1):
        D = [q+(1,) for q in B if not i or q[32]]
        keep.update(z[:-1] for z in r.screen('marked'+str(i),mark(i),D))
    X = r.screen('full',full(),[v for v in X if shorten(v) in keep])
    for v in X:
        check(v[123]==v[132]==0)
        if v[102]==2:
            check(v[122]==1 and v[128]==10)
        else:
            check(v[102]==1 and 6<=v[128]<=9)
    corners([z for z in X if z[44] or not z[56]])
    X = [z for z in X if not z[44] and z[56]]
    check(len(X)==39 and len({z[:102] for z in X})==5)
    check(all(z[46]==2 and z[56]==3 for z in X))
    print('Remaining allocations',len({z[:102] for z in X}))
    return X


def main():
    Q = fork8.main()
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    return run(Q)


if __name__=='__main__':
    main()
