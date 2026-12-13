"""Integer rank-three tests for caps 5,6. No external modules."""
from itertools import combinations_with_replacement, combinations
from math import comb

PURE = [(0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)]
MIX = [(0,1),(0,7),(1,4),(2,3),(3,0),(3,6)]
WINDOW = [(0,5),(3,2),(0,3),(1,2),(2,5),(3,4),(1,4),(2,3)]


def check(condition):
    if not condition:
        raise ValueError("inconsistent rank calculation")


def moments(k,x,y):
    g = 2**(k-x)
    return (2**x,2**y,(g-2**(11-k-y))//3,g,2**(11-k-y))


def sums(k,states,counts):
    return [sum(a*b for a,b in zip(counts,col))
            for col in zip(*(moments(k,x,y) for x,y in states))]


def targets(p,q=(0,0,0,0),m=0,a=0):
    b,c,r,s = q
    U = moments(0,0,5)
    V = sums(1,[(0,5),(1,4)],[11-p,p])
    W = sums(2,[(0,5),(1,4),(2,3),(2,1),(2,7),(0,1),(0,7),(0,3),(2,5)],
             [comb(11-p,2)-b-c,p*(11-p)-m,comb(p,2)-r-s,b,c,r,s,a,m-a])
    def poly(j,l,sign):
        return (56*U[j]-21*V[j]+6*W[j]+sign*(W[l]-6*V[l]+21*U[l]))
    q0 = U[3]
    q1 = V[3]-7*q0
    q2 = W[3]-7*q1-20*q0
    q5 = U[4]//2
    q4 = (V[4]-11*q5)//2
    q3 = 4*(W[4]-11*q4-25*q5)
    return (poly(0,1,1),poly(1,0,1),poly(2,2,-1),(30*q0+20*q1+7*q2+q3)%7)


def test(states,counts,goal):
    check(sum(counts)==165 and min(counts)>=0)
    f,c,t,g,_ = sums(3,states,counts)
    check((f,c,t,g%7)==goal)


def inventories(q):
    goal = targets(5,q)
    f,c,t,g = goal
    n = 135
    for v in range(31):
        for d in range(31-v):
            for b in range(31-v-d):
                # Counts by first exponent on the 30 monochromatic triples.
                z = 30-b-d-v
                fp = 30+b+3*d+7*v
                F = f-fp
                G = g-8*z-4*b-2*d-v
                # B,V,X count mixed triples with first exponent 2,3,0.
                e = 32*fp-12*n+14*F-c
                if e%9:
                    continue
                for B in range((12*n-4*F-G)%7,min(n,(F-n)//3)+1,7):
                    for V in range((2*(e//9)-B)%7,min(n-B,(F-n-3*B)//7)+1,7):
                        X = 2*n+2*B+6*V-F
                        if X<0:
                            continue
                        Y = n-X-B-V
                        if (b+v+Y+V-85)%3:
                            continue
                        u = 32*fp+16*n-14*X-8*B-15*V-c
                        r = -4*n-36*X-6*B-81*V-t
                        if u%63 or r%21:
                            continue
                        u,r = u//63,r//21
                        if (r-u)%3:
                            continue
                        # i,j,k are the low complementary states of b,d,v.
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
                                    yield counts


def up_to_two():
    for n in range(3):
        for indices in combinations_with_replacement(range(4),n):
            q = tuple(indices.count(i) for i in range(4))
            for counts in inventories(q):
                yield q+counts


def graphs(p):
    # Transpose if convenient. Blue vertices with identical neighborhoods
    # are interchangeable, and the red labels may be retained throughout.
    small,big = sorted((p,11-p))
    options = [set(c) for k in range(0,small+1,3)
               for c in combinations(range(small),k)]
    for cols in combinations_with_replacement(options,big):
        rows = [sum(v in c for c in cols) for v in range(small)]
        if any(d%3 for d in rows):
            continue
        m = sum(rows)
        # The odd pairs are exactly the complement in the bipartite graph.
        n2 = sum(comb(big-d,2) for d in rows)
        n2 += sum(comb(small-len(c),2) for c in cols)
        n1 = 9*(p*(11-p)-m)-2*n2
        yield m,165-n1-n2,n1,n2


def restricted(p,pattern):
    m,n0,n1,n2 = pattern
    for a in range(m+1):
        goal = targets(p,m=m,a=a)
        f,c,t,g = goal
        for r in range(n0+1):
            A = f-n0-7*r-n1-2*n2
            D = c-32*n0+28*r-8*n1-16*n2
            E = t+21*r+8*n1+4*n2
            if (D+4*A)%36:
                continue
            for z2 in range(n1+1):
                z3 = (D+4*A)//36-z2
                j = 15*z2+24*z3-E-3*A
                if j%9:
                    continue
                z1 = j//9
                z0 = n1-z1-z2-z3
                v = A-z1-3*z2-7*z3
                if v%2 or min(z0,z1,z3,v)<0 or v>2*n2:
                    continue
                v //= 2
                counts = (n0-r,r,z0,z1,z2,z3,n2-v,v)
                if sums(3,WINDOW,counts)[3]%7==g:
                    test(WINDOW,counts,goal)
                    yield a,counts


def window():
    for p in (2,5,8):
        patterns = sorted(set(graphs(p)))
        for pattern in patterns:
            candidates = list(restricted(p,pattern))
            print(p,pattern,len(candidates))
            if p==5 and pattern[0]==0:
                check((0,(20,10,0,0,0,0,75,60)) in candidates)
            else:
                check(not candidates)


if __name__ == '__main__':
    from collections import Counter
    window()
    result = Counter(row[:4] for row in up_to_two())
    print(result)
    check(result=={(0,0,0,0):14,(1,1,0,0):296,(1,0,0,1):298,
                   (0,1,1,0):298,(0,0,2,0):10,(0,0,1,1):147})
