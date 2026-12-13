"""Refine the triple populations using the graphs at individual vertices."""
from functools import lru_cache
from itertools import product
from profiles import aggregates, triples, R, I, flip, swaps, dot


def degree_lists(n,m):
    # Map the number of internal edges to possible lists of cross degrees.
    out = {}
    def extend(d,cap):
        if len(d)<n:
            for v in range(cap+1):
                extend(d+(v,),v)
            return
        if sum(d)%2:
            return
        for l in range(1,n+1):
            if sum(d[:l])>l*(l-1)+sum(min(l,v) for v in d[l:]):
                return
        cross = out.setdefault(sum(d)//2,set())
        for t in product(*(range(v%3,m+1,3) for v in d)):
            cross.add(tuple(sorted(t,reverse=True)))
    extend((),n-1)
    return out


def links(n,m):
    # Return counts of red-red, mixed and blue-blue edges in the link.
    a,b = degree_lists(n,m),degree_lists(m,n)
    allowed = set()
    for red,lists in a.items():
        for blue,other in b.items():
            for d in lists:
                candidate = (red,sum(d),blue)
                if candidate in allowed:
                    continue
                for e in other:
                    if sum(d)==sum(e) and all(sum(d[:l])<=sum(min(l,v) for v in e)
                                               for l in range(1,n+1)):
                        allowed.add(candidate)
                        break
    return allowed


def patterns(z,red,allowed):
    # Counts of incident triples with i=0,1,2,3 red members.
    cap = (0,21,28,6) if red else (15,30,10,0)
    lower = [m-n+sum(z[6*i:6*i+6]) for i,(m,n) in enumerate(zip(cap,(35,105,70,10)))]
    active = [j for j in range(24) if cap[I[j]] and z[j] and j not in swaps]
    for vals in product(*(range(min(z[j],cap[I[j]])+1) for j in active)):
        q = [0]*24
        for j,v in zip(active,vals):
            q[j] = v
        offset = dot(R,q)
        outer = 18 if red else 4
        for d in range(min(z[outer],cap[I[outer]])+1):
            q[outer] = d
            value = offset+R[outer]*d
            if value%2:
                continue
            for b in range(min(z[8],cap[1])+1):
                c = b-value//2
                if not 0<=c<=min(z[14],cap[2]):
                    continue
                q[8],q[14] = b,c
                if not all(lower[i]<=sum(q[6*i:6*i+6])<=cap[i] for i in range(4)):
                    continue
                O = [dot(flip[j:j+6],q[j:j+6]) for j in range(0,24,6)]
                edges = (O[3],O[2],O[1]) if red else (O[2],O[1],O[0])
                if edges in allowed:
                    yield tuple(q)


def decompose(z,red,allowed):
    target = tuple(a*(i if red else 3-i) for a,i in zip(z,I))
    J = [j for j,w in enumerate(target) if w]
    def project(t):
        return tuple(t[j] for j in J)
    C = [project(q) for q in patterns(z,red,allowed)]
    if not C:
        return False
    @lru_cache(None)
    def search(m,w):
        if not any(w):
            return m==0 or tuple(w) in C
        if not m:
            return False
        options = [v for v in C if all(a<=b for a,b in zip(v,w))]
        if not options:
            return False
        for j,b in enumerate(w):
            if b>m*max(v[j] for v in options) or b<m*min(v[j] for v in options):
                return False
        t = min((j for j,b in enumerate(w) if b),
                key=lambda j:sum(v[j]>0 for v in options))
        return any(search(m-1,tuple(b-a for a,b in zip(v,w)))
                   for v in options if v[t])
    return search(5 if red else 7,project(target))


if __name__=='__main__':
    red,blue = links(4,7),links(5,6)
    print('Link counts',len(red),len(blue))
    total = []
    for w in sorted(aggregates()):
        good = [z for z in triples(w) if decompose(z,True,red) and decompose(z,False,blue)]
        if good:
            print(w,len(good))
            total.extend(good)
    print('Populations',len(total),'range',min(map(sum,total)),max(map(sum,total)))
