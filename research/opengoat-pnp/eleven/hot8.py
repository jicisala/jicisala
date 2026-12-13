"""Exact elimination of both active-red graphs in the height-ten case."""
from itertools import product
from pathlib import Path
from math import comb, prod
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "higher"))
from flowproof import pred, require, values, SCALE


def expand(entries,n):
    a = [0]*n
    for i,t in entries:
        require(type(i) is int and 0<=i<n and type(t) is int and a[i]==0 and t!=0)
        a[i] = t
    return a


def system(branch):
    # c, five inactive reds, two active reds, then the blue block(s).
    if branch in (0,1):
        P = ((1,5,2,3), (1,5,2,2,1))[branch]
        C = (1,1,1)+(0,)*(len(P)-3)
    else:
        # Triangle variant, with optional marks in either color.
        P,C = branch
    H = 10
    parts = list(product(*(range(t+1) for t in P)))
    states = []
    for S in parts:
        k = sum(S)
        if k > 5:
            continue
        i = sum(q*c for q,c in zip(S,C))
        for x in range(k+1):
            if k <= 1 and x != i:
                continue
            for y in range(min(11-k,H)+1):
                if (x+y)%2 == 0:
                    continue
                if k <= 2 and pred(k,x,y) != (i if k==2 else 0):
                    continue
                if k==1 and ((y==10) != bool(S[0])):
                    continue
                if S[0]:
                    if k==2 and y!=9:
                        continue
                    if k==3 and pred(k,x,y)==2:
                        continue
                states.append((S,x,y))
    def comp(S):
        return tuple(n-s for n,s in zip(P,S))
    def choose(S,J):
        return prod(comb(s,j) for s,j in zip(S,J))
    V = [(values(sum(S),x,y),values(11-sum(S),y,x)) for S,x,y in states]
    rows,rhs = [],[]
    def add(v,b=0):
        if b or any(v):
            rows.append(v)
            rhs.append(b)
    for J in parts:
        if sum(J) > 5:
            continue
        add([int(S==J) for S,x,y in states],choose(P,J))
        factors = [((-1)**sum(S)*choose(S,J),(-1)**sum(S)*choose(comp(S),J)) for S,x,y in states]
        for t,cap in enumerate((5,6,10,8,9,9,10,10)):
            if cap+sum(J)<11:
                add([s*u[t]-r*v[t] for (s,r),(u,v) in zip(factors,V)])
        if J[0]==0 and sum(J)==2:
            add([int(S[1:]==J[1:])*(int(pred(3,x,y)==1) if S[0] else -(x%2))
                 for S,x,y in states])

    inequalities = []
    for T in product(*(range(u+1) for u in P[1:])):
        if sum(T) not in (2,3):
            continue
        n = choose(P[1:],T)
        if branch == 0:
            q = T[1]*T[2]
            split = False
        elif branch == 1:
            o,a,b,e = T
            q = comb(a,2)+comb(b,2)+a*e+max(0,a+b-2)
            split = a==b==1
        else:
            q = comb(sum(t for t,c in zip(T,C[1:],strict=True) if not c),2)
            split = False
        if sum(T)==2:
            add([int(S[1:]==T and S[0] and x%2==0) for S,x,y in states],
                n//2 if split else q*n)
        elif not split:
            for u in range(3):
                add([int(S[1:]==T)*(int(pred(4,x,y)==u) if S[0] else -int((x%2-q)%3==u))
                     for S,x,y in states])
        else:
            # Half the triples have q edges, half q+1.
            def count(u):
                return [int(S[1:]==T and S[0] and pred(4,x,y)==(u-q)%3) for S,x,y in states]
            plus,minus = count(1),count(-1)
            add([int(S[1:]==T and not S[0] and x%2==1)-plus[l]+minus[l]
                 for l,(S,x,y) in enumerate(states)], n//2)
            inequalities += [(plus,n//2),(minus,n//2)]
    equality_count = len(rows)
    for u,h in inequalities:
        add(u,h)
    # Balance odd-neighbor incidences for each oriented stratum.
    size = len(states)
    oriented = {}
    for z,(S,x,y) in enumerate(states):
        oriented.setdefault(S,[]).append((z,x,y))
        oriented.setdefault(comp(S),[]).append((z,y,x))
    for J in parts:
        k = sum(J)
        for change,n in ((-1,k),(1,11-k)):
            if not n:
                continue
            lo,hi = [0]*size,[0]*size
            for h,v in enumerate(J):
                T = list(J)
                T[h] += change
                for z,x,y in oriented.get(tuple(T),()):
                    count = (P[h]-v+1 if change<0 else v+1)*(x%2)
                    lo[z] -= count
                    hi[z] += count
            for z,x,y in oriented.get(J,()):
                r = pred(k,x,y)
                if change>0:
                    r = (5+x%2-r)%3
                lo[z] += r
                hi[z] -= n-(n-r)%3
            add(lo)
            add(hi)
    return rows,rhs,equality_count,states


def common(states):
    def indicator(fn):
        return [int(fn(S[0],S[1],S[2],sum(S[3:]),sum(S[1:]),x,y))
                for S,x,y in states]
    J = indicator(lambda c,o,a,b,k,x,y: c and k==2 and y<8)
    JB = indicator(lambda c,o,a,b,k,x,y: c and b==k==2 and y<8)
    return J,JB


def verify(branch,record):
    rows,b,m,S = system(branch)
    J,JB = common(S)
    cases = record.copy()

    def step(g,u):
        w = expand(cases.pop(0),len(rows))
        require(all(q>=0 for q in w[m:]))
        # Keep the products sparse.
        a = [-SCALE*j for j in g]
        for t,row in zip(w,rows,strict=True):
            if t:
                for j,x in enumerate(row):
                    if x:
                        a[j] += t*x
        require(sum(t*y for t,y in zip(w,b,strict=True))-1024*min(a)<(u+1)*SCALE)

    for cost,u in zip((J,[-v for v in J],JB,[-v for v in JB]), (8,-8,branch,-branch),strict=True):
        step(cost,u)
    rows[:0] = [J,JB]
    b[:0] = [8,branch]
    m += 2
    entries,final = cases
    cases = []
    absent = set()
    for obj,u,weights in entries:
        require(type(u) is int)
        g = expand(obj,len(S))
        cases.append(weights)
        step(g,u)
        if u == 0 and min(g) >= 0:
            absent.update(i for i,t in enumerate(g) if t)
        rows.append(g)
        b.append(u)
    def degree(j,sign=1):
        return [sign*T[j]*int(T[0]==0 and sum(T)==2 and x==1) for T,x,y in S]
    if branch == 0:
        tests = [(degree(2,-1),-1),(degree(2),5),(degree(1,-1),-31)]
    else:
        # Every Q edge touching a member of the joined blue pair B
        # lies in A-B or B-B. Verify that y < 7 is excluded there.
        for i,(T,x,y) in enumerate(S):
            c,o,a,blue,e = T
            if c==1 and o==e==0 and a+blue==2 and blue>0 and y<7:
                require(i in absent)
        tests = [(degree(3,-1),-13)]
    for (goal,upper),weights in zip(tests,final,strict=True):
        cases.append(weights)
        step(goal,upper)
    print(branch,len(entries),'rounded rows, excluded')


if __name__=='__main__':
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for branch in (0,1):
        verify(branch,data[branch])
