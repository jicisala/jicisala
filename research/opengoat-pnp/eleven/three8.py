"""Exactly three errors among pairs with eight reds and the expected parities."""
import json
from pathlib import Path
from functools import lru_cache

import red8 as r
from red8 import PURE, MIX, R0, R2, sub, minus, dot, check


def two_triples(d):
    P = tuple(v for v in (3-d,3-d,d,2+d,3) if v)
    C = (1,)*(len(P)-1)+(0,)
    A,b,m,V,K = r.system(P,C,True)
    for j in (0,1):
        K.append([int(sum(s)==3 and s[j]==3-d and (not d or s[2]==d) and y==8)
                  for s,x,y in V])
    return A,b,m,V,K


def mark(both=False,extensions=False):
    P,C = ((2,6,2,1),(1,1,0,0)) if both else ((2,6,3),(1,1,0))
    A,b,m,V,K = r.system(P,C,True)
    K += [[int(sum(s)==2 and s[0]==j and x==0 and y==v) for s,x,y in V]
          for j in (2,1) for v in (1,7)]
    if both:
        K += [[int(s==(0,0,2,0) and y==t) for s,x,y in V] for t in (1,7)]
    if extensions:
        K += [[int(sum(s)==3 and s[0]==2 and (x,y)==z) for s,x,y in V]
              for z in PURE+MIX]
    return A,b,m,V,K


def lists(w):
    return minus(w[4:11],w[17:24]), minus(w[11:17],w[24:30]), w[24:30]


@lru_cache(None)
def extremum(u,n,high=True):
    L = R0 if len(u)==7 else R2
    values = sorted([x for t,x in zip(u,L,strict=True) for _ in range(t)],reverse=high)
    check(n<=len(values))
    return sum(values[:n])


def lower(w):
    A,C,H = lists(w)
    if not A[6]:
        return True
    rest = A[:6]+(A[6]-1,)
    return (88 + extremum(rest,20,False) + extremum(C,21,False)
            + extremum(H,3,False) <= r.pair_sum(w)-115)


def extensions(w):
    A,C,H = lists(w)
    need = 2*(r.pair_sum(w)-115)+390-15*w[32]-extremum(H,6)
    for u in sub(A,6):
        residue = (u[1]+u[2]+u[5]+u[6])%3
        bound = 2*dot(u,R0)+extremum(minus(A,u),30)
        for v in sub(C,3):
            if (r.odd(v)+residue)%3==0:
                if bound+2*dot(v,R2)+extremum(minus(C,v),36)>=need:
                    yield w+u+v


def main():
    Q = [(0,0,2,1),(0,0,1,2),(1,0,1,1),(0,1,1,1)]
    W = [w for q in Q for w in r.inventories(q)]
    W = r.screen('totals',r.system((8,3),(1,0)),W)
    W = [z for w in W for z in r.divide(w)]
    W = r.screen('divisions',r.system((8,3),(1,0),True),W)

    # Two exceptional red pairs at y=7.
    T = [w for w in W if w[3]==2 and next(r.allocate(w),None) is not None]
    print('Two pairs, after allocation',len(T))
    check(all(lists(w)[0][6]==2 for w in T))
    for d in range(3):
        check(not r.screen('two'+str(d),two_triples(d),[w+(1,1) for w in T]))

    # One such pair E.
    U = [w+(0,1,t,0) for w in W if w[3]==1 for t in range(w[2]+1)]
    U = r.screen('red edge',mark(),U)
    blue = sorted({w[:30] for w in U if w[0]+w[1]})
    good = set(r.blue_pairs(blue,'blue pairs',True))
    Z = [w+w[:2] for w in U if w[:30] in good]
    B = r.screen('both',mark(both=True),Z)
    U = [w for w in U if not w[0]+w[1]]+[w[:34] for w in B]
    U = [w for w in U if not w[1] or next(r.allocate(w[:30]),None) is not None]
    print('After blue allocation test',len(U))
    U = [w for w in U if lower(w)]
    print('After lower bound',len(U))
    W = [z for w in U for z in extensions(w)]
    W = r.screen('extensions',mark(extensions=True),W)
    print('Distinct divisions',len({w[:30] for w in W}))
    print('Distinct inventories')
    for z in sorted({w[4:17] for w in W}):
        print(*z[:7],'|',*z[7:])
    for w in W:
        check(w[:4]==(0,0,2,1) and w[10]==0)
    return W


if __name__=='__main__':
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    main()
    print('All checks passed.')
