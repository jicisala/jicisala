"""Consequences of three changed pairs with eight reds."""
from pathlib import Path
import json

import red8 as r
import three8 as t
from red8 import PURE, MIX, R0, R2, dot, odd, minus, sub, check


def profile(w):
    """Counts additional to the 47 entries from three8."""
    A,C,H = t.lists(w)
    u,v = w[34:41],w[41:]
    A,C = minus(A,u),minus(C,v)
    need = (dot(A,R0)+dot(C,R2)+dot(H,R2)
            -804+15*w[32]+2*(dot(u,R0)+dot(v,R2)))
    def odd_red(z):
        return z[1]+z[2]+z[5]+z[6]
    by_value = {}
    for h in sub(H,18):
        key = dot(h,R2),(odd(H)-odd(h))%3
        by_value.setdefault(key,[]).append(h)
    for a in sub(A,20):
        p = (odd_red(A)-odd_red(a)+2*odd_red(u))%3
        target = need-dot(a,R0)
        for c in sub(C,45):
            if (odd(C)-odd(c)+2*odd(v))%3!=p:
                continue
            for h in by_value.get((target-dot(c,R2),p),()):
                yield w+a+c+h


def model():
    A,b,m,V,K = t.mark(extensions=True)
    K += [[int(sum(s)==3 and s[0]==0 and s[1]==a and (x,y)==z)
           for s,x,y in V] for a,L in [(3,PURE),(2,MIX),(1,MIX)] for z in L]
    return A,b,m,V,K


def marked():
    A,b,m,V = r.eight56.system((2,1,5,3),(1,1,1,0))
    _,_,_,U,K = model()
    indices = [U.index(((i,j+k,l),x,y)) for (i,j,k,l),x,y in V]
    K = [[row[i] for i in indices] for row in K]
    K += [[int(s==(2,1,0,0) and (x,y)==z) for s,x,y in V] for z in PURE]
    return A,b,m,V,K


def main():
    r.DATA.update(json.loads(Path(t.__file__).with_suffix('.json').read_bytes()))
    W = t.main()
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    check(len(W)==154)
    rows = []
    hand = 0
    for w in W:
        A,C,H = t.lists(w)
        if A[0]+A[3]+A[4]==7:
            check(odd(C)==6)
            hand += 1
            continue
        if w[4]==6 or w[32]==2 or not (w[17] or w[19]):
            rows.append(w)
        else:
            check(w[8]+w[12]==w[38]+w[42]==2)
            check(w[32]<=1)
            check(w[4]<6 and w[17]+w[19]==1)
    print('Excluded by the five-edge bound',hand)
    print('Cases for the remaining tests',len(rows))
    Q = [v for w in rows for v in profile(w)]
    Q = r.screen('sum',model(),Q)
    S = [v+r.eight56.unit(j) for v in Q for j in range(7) if v[34+j]]
    valid = set(r.screen('mark',marked(),S))
    check(not any(all(v+r.eight56.unit(j) in valid for j in range(7) if v[34+j])
                  for v in Q))
    print('All additional exclusions verified.')


if __name__=='__main__':
    main()
