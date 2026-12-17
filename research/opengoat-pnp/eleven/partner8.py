"""Integer checker for the changed partners of the distinguished red."""
from functools import lru_cache
from itertools import combinations as choose, permutations, product
from pathlib import Path
import json

import trace8 as T
import red8 as r
from red8 import check, sub, odd, minus, MIX, PURE, eight56


def corners(q):
    L = q[129:132]
    lim = tuple(min(q[60+18*j], 7-L[j]) for j in range(3))
    states = T.crown8.states(4)
    for z in states:
        for h in sub(minus(q[60:66],q[48:54]),2):
            if T.crown8.pred(4,*z)!=odd(h) or odd(h)>L[0]:
                continue
            for t in sub(lim,q[128]):
                if 0<=t[0]-h[0]<=5-L[0]+odd(h):
                    yield q+h+tuple(int(z==s) for s in states)+t


def short(q):
    return T.shorten(q)+q[133:160]


@lru_cache(None)
def corner_model():
    A,b,m,V,K = T.base()
    K = K.copy()
    K += [[int(s==(1,1,0,1,0) and (x,y)==z) for s,x,y in V] for z in MIX]
    K += [[int(s==(2,1,0,1,0) and (x,y)==z) for s,x,y in V] for z in T.crown8.states(4)]
    K.append([int(sum(s)==3 and s[1] and s[3] and s[4]==0 and (x,y)==(0,1))
              for s,x,y in V])
    return A,b,m,V,K


def totals(q):
    return q[:47]+q[102:103]+(q[105]+q[111]+q[117],)+q[121:129]+(sum(q[129:132]),)


def stars(q,i):
    for p in range(i,min(6,q[124]+i)+1):
        c = p%3
        if c>sum(q[129:132]):
            continue
        for a in range(min(q[122],6-p)+1):
            for x in range(4-c):
                yield totals(q)+(1,p,a,c,x)


def model(i,level):
    if i:
        P,G,pair = (1,1,1,5),((0,1),(2,),(3,)),(0,2)
    else:
        P,G,pair = (2,1,1,4),((0,),(1,),(2,3)),(2,1)
    P += (3,) if level==0 else (1,2)
    A,b,m,V = eight56.system(P,(1,)*4+(0,)*(len(P)-4))

    def collapse(s):
        l = sum(s[4:])
        return tuple(sum(s[j] for j in g) for g in G)+(
            (min(l,1),max(l-1,0)) if level==0 else s[4:])
    _,_,_,Z,W = corner_model()
    h = {v:j for j,v in enumerate(Z)}
    J = [h[(collapse(s),x,y)] for s,x,y in V]
    K = [[row[j] for j in J] for row in (W if level else W[:47])]
    if not level:
        K.append([int(collapse(s)[1] and sum(s)==2 and (x,y)==(0,1)) for s,x,y in V])
        K.append([int(collapse(s)[1] and sum(s)==3 and s[-1]==2 and x==1) for s,x,y in V])
        K += [[int(collapse(s)[1] and sum(s)==3 and collapse(s)[0]<2 and s[-1]==0 and (x,y)==z)
               for s,x,y in V] for z in PURE]
        K.append([int(collapse(s)[1] and sum(s)==3 and s[-1]==1 and (x,y)==(0,1)) for s,x,y in V])
        K.append([int(collapse(s)[1] and sum(s)==3 and s[-1]==1 and x%2) for s,x,y in V])
    a,g = pair
    K.append([int(sum(s)==2 and s[a] and s[g] and x==0) for s,x,y in V])
    if level!=1:
        def row(rule):
            return [int(s[a] and s[g] and sum(s)==3 and rule(s,x,y)) for s,x,y in V]
        K.extend([row(lambda s,x,y: not sum(s[4:]) and x%2==0),
                  row(lambda s,x,y: not sum(s[4:]) and x==1),
                  row(lambda s,x,y: sum(s[4:]) and x%2),
                  row(lambda s,x,y: sum(s[4:]) and x==0)])
        if level==2:
            K.extend([row(lambda s,x,y: s[4] and x%2),row(lambda s,x,y: s[4] and x==0)])
    return A,b,m,V,K


def points(q,i,survivors):
    for z in stars(q,i):
        if z not in survivors:
            continue
        d,a,c,x = z[-4:]
        for c0,x0 in [(0,0),(1,0),(0,1)]:
            if c0>c or x0>x or c+x-c0-x0>2:
                continue
            if i:
                if c0>q[135] or x0>q[133] or 1-x0-c0>q[136]:
                    continue
            else:
                if c0>q[129]-q[135] or x0>q[159]-q[133]:
                    continue
            yield short(q)+z[-5:]+(c0,x0)


def screen(name,model,D):
    return set(r.screen(name,model,sorted(set(D))))


def graph_test():
    # Red labels 0,1 are E, 2 is u, and 3 is the other even extension of E.
    V = tuple(range(8))
    W = (0,1,3,4,5,6,7)
    E = (0,1)
    edges = list(choose(W,2))
    free = edges[1:]
    count = [0]*5
    seen = set()
    for subset in choose(free,9):
        L = (E,)+subset
        p = {i:sum(i in e for e in L) for i in W}
        if sum(v%3 for v in p.values())!=2 or L in seen:
            continue
        for perm in permutations(range(4,8)):
            f = (0,1,2,3)+perm
            seen.add(tuple(sorted(tuple(sorted((f[i],f[j]))) for i,j in L)))
        count[0] += 1
        # A is the (1,0) triple minus u. B lists the two (0,1) partners at u.
        AB = [(a,b) for a in free if a not in L for b in free
              if all(p[i]>=3 and ((p[i]<6)==(i in a)) for i in b)]
        if not AB:
            continue
        count[1] += 1
        # The ordinary extra (1,6) triple is M.
        choices = [(a,b,M) for a,b in AB for M in choose(W,3) if M[:2]!=E]
        for extra in edges:
            if extra in L or extra in ((0,3),(1,3)):
                continue
            d = {i:p[i]+int(i<4) for i in W}
            c = {i:p[i]+int(i<4)*2+3*(i in extra)+p[i]%3 for i in W}
            hs = [[h for h in range(4) if h%3==c[i]%3 and c[i]>=6-2*h]
                  for i in W]
            for n in product(*hs):
                if not n[0] or sum(n)!=10:
                    continue
                count[2] += 1
                base = {}
                for i,h in zip(W,n):
                    shift = (-15,-33,0,-27,-9,-9,-9,-9)[i]
                    v = 2*(c[i]+h-d[i])+shift+9*int(i<4)
                    check(v%3==0)
                    base[i] = v//3
                for a,b,M in choices:
                    count[3] += 1
                    if all(0<=base[i]+6*(i in M)-(i in a)+5*(i in b)<=4-p[i]%3
                           for i in W):
                        count[4] += 1
    print('Red graph test',count)
    check(count[-1]==0)


def run(Q):
    U = sorted({v for q in Q for v in corners(q)})
    W = screen('combined',corner_model(),[short(q) for q in U])
    V = screen('tuples',T.extra(True),[q for q in U if short(q) in W])
    check(all(sum(q[129:132])<=2 and q[32] in (0,1) for q in V))
    check(all(sum(q[129:132])==2 and q[34:41]==(1,0,4,0,1,0,0)
              and q[121:128]==(0,1,0,9,0,10,0) for q in V if q[102]==2))
    check(all((q[34],q[124]+1,q[122],q[128])==(1,10,1,10) for q in V if q[102]==2))
    for i in (1,0):
        H = [q for q in V if not i or q[32]]
        Y = screen('Y'+str(i),model(i,0),[z for q in H for z in stars(q,i)])
        for q in H:
            for z in stars(q,i):
                if z in Y and q[102]==2:
                    p,a = z[-4:-2]
                    check(p>=3 and a==int(p<6))
        M = screen('mark'+str(i),model(i,1),[short(q)+(1,) for q in H])
        H = [q for q in H if short(q)+(1,) in M and q[102]==1]
        if i:
            Z = screen('star1',model(i,2),[z for q in H for z in points(q,i,Y)])
            check(not Z)
        else:
            S = sorted(q for q in H if any(z in Y for z in stars(q,i)))
            for q in S:
                state = T.crown8.states(4)[q[139:159].index(1)]
                check(q[34:41]==(1,0,4,0,1,0,0) and q[122]==q[121]==0)
                check((q[124]+1,q[128],state) in (
                    (7,8,(4,7)), (9,6,(2,7)), (10,6,(4,7))))
                check(all(z[-4]>=3 for z in stars(q,0) if z in Y))
    graph_test()
    print('Cases, records, allocations',len(S),len({q[:133] for q in S}),len({q[:102] for q in S}))
    return S


def main():
    Q = T.main()
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    return run(Q)


if __name__=='__main__':
    main()

