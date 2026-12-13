"""Parity of triples is sufficient at caps (5,6)."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys
import json

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'eleven'))
from parity import base, bound, dot, SCALE
from ranks import PURE, MIX, check, targets, test


def system():
    A,B,m,V = base((5,6),(1,0))
    def allowed(s,x,y):
        k = sum(s)
        if k==3:
            return (x-s[0])%2==0
        if k==4:
            r = (x+5-y)//2
            return ((k-r if x%2 else r) - (s[1] if s[0]%2 else s[0]))%3==0
        return True
    sel = [j for j,v in enumerate(V) if allowed(*v)]
    A = [[row[j] for j in sel] for row in A]
    V = [V[j] for j in sel]
    K = [[int(sum(s)==2 and s[0]==i and x==2-i and y==t)
          for s,x,y in V] for i in (0,2) for t in (1,7)]
    K += [[int(sum(s)==3 and (x,y)==z) for s,x,y in V] for z in PURE+MIX]
    return A,B,m,V,K


def filter_rows(rows,weights,model,width):
    A,B,m,V,K = model
    for w in weights:
        d = bound(K[:width]+A,[0]*width+B,m+width,w,[0]*len(V))
        rows = [r for r in rows if d+dot(r,w[:width])>=0]
    return rows


def parity_inventories(q):
    # The counts below use the letter order of eleven/ranks.md.
    goal = targets(5,q)
    f,c,t,g = goal
    n = 135
    for v in range(11):
        b = 10-v
        for d in range(21):
            z = 20-d
            fp = 30+b+3*d+7*v
            F = f-fp
            G = g-8*z-4*b-2*d-v
            # X+B=60, Y+V=75. Thus F=2n-60+3B+6V.
            for V in range(76):
                Y = 75-V
                zB = F-2*n+60-6*V
                if zB%3 or not 0<=zB<=180:
                    continue
                B = zB//3
                X = 60-B
                if (4*n+4*X-2*B-3*V-G)%7:
                    continue
                u = 32*fp+16*n-14*X-8*B-15*V-c
                r = -4*n-36*X-6*B-81*V-t
                if u%63 or r%21:
                    continue
                u,r = u//63,r//21
                if (r-u)%3:
                    continue
                for i in range(b+1):
                    for k in range(v+1):
                        h = i-k-(r-u)//3
                        if not 0<=h<=V:
                            continue
                        for j in range(d+1):
                            L = i+2*j+4*k-h-u
                            if L%2 or not 0<=L<=2*X:
                                continue
                            l = L//2
                            counts = (z,i,b-i,j,d-j,k,v-k,X-l,l,Y,B,V-h,h)
                            test(PURE+MIX,counts,goal)
                            yield q+counts


def incidence(row):
    b,c,d,e = row[:4]
    R2 = 385-9*b+33*c-3*d+39*e
    target = 5*(260-6*d+78*e)+5*(R2-435)
    def red(x,pure):
        return 3*(x%2) if pure else 2-(x%2)
    weights = [red(x,j<7)*((2**x+2**y)//3)
               for j,(x,y) in enumerate(PURE+MIX)]
    return dot(row[4:],weights)==target


def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    model = system()
    A,B,m,V,K = model
    g = [sum(c) for c in zip(*K[:4])]
    num = bound(A,B,m,data['height'],g)
    print('wrong pairs at most',num,'/',SCALE)
    check(num<8*SCALE)
    q = [tuple(ids.count(i) for i in range(4))
         for n in range(8) for ids in combinations_with_replacement(range(4),n)]
    q = filter_rows(q,data['pairs'],model,4)
    triples = [r for z in q for r in parity_inventories(z)]
    marked = [r for r in triples if incidence(r)]
    result = filter_rows(marked,data['triples'],model,17)
    counts = (len(q),len(triples),len(marked),len(result))
    print('counts',counts)
    check(counts==(50,544,7,1))
    check(result==[(0,0,0,0,20,0,0,0,0,10,0,0,0,75,60,0,0)])
    print('All pairs agree.')


if __name__=='__main__':
    verify()
