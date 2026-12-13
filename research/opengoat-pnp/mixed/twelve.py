"""Exact integer checks on twelve coordinates for complementary caps (5,7) and (6,6)."""
from itertools import product
import json
from math import comb, prod
from pathlib import Path

SCALE = 10**13


def system(a, p, L=3, mark=(0, 0), prefix=-1, fix=None, judgement='loss', labels=False):
    b = 12-a
    u, v = mark
    parts = (u, v, p-u, 12-p-v)
    groups = list(product(*(range(t+1) for t in parts)))
    funcs = []
    for r,s,t,w in product(range(3), repeat=4):
        d = r*a + s*(a-1) + t*b + w*(b-1)
        if 0 < d < 12:
            funcs.append((d,r,s,t,w))
    funcs.sort()
    states, sizes, cost, tags = [], [], [], []
    for S in groups:
        U = tuple(h-k for h,k in zip(parts,S))
        i, j = S[0]+S[2], S[1]+S[3]
        k = i+j
        if (k,S) > (12-k,U):
            continue
        size = prod(comb(h,m) for h,m in zip(parts,S))
        sizes.append((S, size//2 if S == U else size))
        for x in range(k+1):
            if k <= L and x != i:
                continue
            for y in range(13-k):
                if (x+y-a)%2 or (S == U and x > y):
                    continue
                if k <= L+1:
                    odd = k-i if i%2 else i
                    r = k-odd if x%2 else odd
                    if (y-x-a+2*r)%6:
                        continue
                if k <= prefix and y != a-i:
                    continue
                if fix == 'one' and k == 1 and y != 6*(1-S[1]):
                    continue
                if isinstance(fix,tuple) and S == (u,v,0,0) and (x,y) != fix:
                    continue
                f, g, fc, gc = 2**x, 2**(k-x), 2**y, 2**(12-k-y)
                R, T = f-(-1)**a*fc, g-(-1)**b*gc
                Rc, Tc = fc-(-1)**a*f, gc-(-1)**b*g
                V = [f**r*R**s*g**t*T**w for d,r,s,t,w in funcs]
                Vc = [fc**r*Rc**s*gc**t*Tc**w for d,r,s,t,w in funcs]
                states.append((S,U,V,Vc,(-1)**k))

                if labels:
                    tags.append((S,x,y))
                bad = x != i or y != a-i
                if judgement == 'loss':
                    c = bad
                elif judgement == 'triples':
                    c = k == 3 and bad and (x != j or y != a-j)
                elif judgement == 'none':
                    c = 0
                elif judgement[0] == 'k':
                    c = k == judgement[1] and bad
                elif judgement[0] == 'y':
                    c = k == judgement[1] and y == judgement[2]
                else:
                    raise ValueError(judgement)
                cost.append(int(c))

    rows, rhs = [], []
    for S,size in sizes:
        rows.append([int(state[0] == S) for state in states])
        rhs.append(size)
    for J in groups:
        m = sum(J)
        if m >= 12-funcs[0][0]:
            continue
        def binom(S):
            return prod(comb(s,l) for s,l in zip(S,J))
        factors = [(sgn*binom(S), sgn*binom(U)) for S,U,V,Vc,sgn in states]
        for j,(d,*_) in enumerate(funcs):
            if m+d >= 12:
                continue
            row = [s*state[2][j]+t*state[3][j] for (s,t),state in zip(factors,states)]
            if any(row):
                rows.append(row)
                rhs.append(0)
    if labels:
        return rows,rhs,tags
    return rows,rhs,cost


def cases():
    stages = [
        (5,2,[]), (5,5,[('k',0)]), (5,8,[('k',0),('k',1)]), (5,11,[]),
        (6,0,[('y',0,0),('y',0,12),('k',1)]), (6,3,[('k',0)]),
        (6,6,[('k',0),('k',1),('k',2)])
    ]
    for a,p,steps in stages:
        for j in steps:
            limit = 2 if (a,p,j) == (6,0,('k',1)) else 1
            yield (a,p,*j), dict(a=a,p=p,prefix=j[1]-1,judgement=j), limit
        if (a,p) == (6,0):
            yield (a,p,'one'), dict(a=a,p=p,prefix=0,fix='one',mark=(0,1),judgement='none'), 0
        last = steps[-1][1] if steps else -1
        target = 'loss' if a == p else 'none'
        yield (a,p,'end'), dict(a=a,p=p,prefix=last,judgement=target), int(a==p)
    for k in [0,1]:
        yield ('pair',k), dict(a=6,p=6,L=2,prefix=k-1,judgement=('k',k)), 1
    yield ('pair',2), dict(a=6,p=6,L=2,prefix=1,mark=(2,0),fix=(2,10),judgement='none'), 0
    yield ('pair',3), dict(a=6,p=6,L=2,prefix=2,judgement='triples'), 1


def certificate(rows, rhs, cost, w):
    if len(rows) != len(w) or any(type(t) is not int for t in w):
        raise ValueError("Invalid weights")
    def dot(v):
        return sum(a*b for a,b in zip(v,w,strict=True))
    loss = min(dot(v)-SCALE*c for v,c in zip(zip(*rows),cost,strict=True))
    return dot(rhs)-2048*loss


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    checked = 0
    for key, params, limit in cases():
        value = certificate(*system(**params), data[str(key)])
        print(key,value,"<",limit*SCALE)
        if value >= limit*SCALE:
            raise ValueError(key)
        checked += 1
    print("Verified",checked,"integer inequalities with scale",SCALE)
