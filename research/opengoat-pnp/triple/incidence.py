"""Last incidence pattern on two red blocks and a blue block, modulo seven."""
from math import comb, prod
from itertools import product
from functools import cache
from quintets import inconsistent


def verify():
    sizes = (3, 5, 2)
    C = list(product(*(range(a+1) for a in sizes)))

    def choose(s,t):
        return prod(comb(i,j) for i,j in zip(s,t))

    @cache
    def sign(c):
        x,y,b = c
        r = x+y
        k = r+b
        E2 = comb(k,2)-2*r*b-10*comb(x,2)-4*x*y-comb(y,2)

        def S(d):
            return -sum(comb(y,j)*comb(5-y,2-j)*comb(x+j,d) for j in range(3))

        E3 = (k-2)*E2+S(3)
        E4 = -comb(max(0,k-2),2)*E2+(k-3)*S(3)+S(4)
        h = sum(comb(r,l) for l in range(6))
        if k<=5:
            a = (h+[0,0,E2,E3,E4,S(5)][k])%3
        else:
            a = (h-comb(k-3,3)*E2+comb(k-4,2)*E3-(k-5)*E4+S(5))%3
        if a==0:
            raise ValueError("zero parity sign")
        return 1 if a==1 else -1

    @cache
    def scale(s):
        d = sum(n for i,n in enumerate(s) if n and
                sign(s)!=sign(tuple(a-int(j==i) for j,a in enumerate(s))))
        return 1+pow(2,5-2*d,7)

    rows = []
    for s in C:
        if sum(s)>4:
            row = [choose(s,j)*(-1)**sum(j) for j in C]
            if sum(s)>5:
                rows.append(row+[0])
            rows.append([a*scale(j) for a,j in zip(row,C)]+[0])
        if sum(s)<=1 or (sum(s)==2 and sign(s)==-1):
            rows.append([int(s==t) for t in C]+[1 if sign(s)==1 else 2])

    rank,bad = inconsistent(rows,len(C))
    print("unknowns, equations, rank, inconsistent",len(C),len(rows),rank,bad)
    if not bad:
        raise ValueError("expected inconsistency")


if __name__=="__main__":
    verify()
