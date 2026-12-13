"""Verify three residual sign patterns by elimination over F_7."""
from itertools import product
from math import comb, prod


def check(ok):
    if not ok:
        raise ValueError("quintet test failed")


def inconsistent(rows, width):
    pivot = 0
    for j in range(width):
        k = next((h for h in range(pivot,len(rows)) if rows[h][j]%7),None)
        if k is None:
            continue
        rows[k],rows[pivot] = rows[pivot],rows[k]
        inv = pow(rows[pivot][j], -1, 7)
        lead = rows[pivot] = [inv*a%7 for a in rows[pivot]]
        for h in range(pivot+1,len(rows)):
            if rows[h][j]%7:
                rows[h] = [(a-rows[h][j]*b)%7 for a,b in zip(rows[h],lead)]
        pivot += 1
    return pivot,any(all(x%7==0 for x in row[:-1]) and row[-1]%7
                     for row in rows[pivot:])


def verify(n,c):
    # Red, attached blue, other blue.
    P = (5,c,n-5-c)
    parts = list(product(*(range(t+1) for t in P)))

    def sign(s):
        a,b,_ = s
        k = sum(s)
        phi = 1+int(n==11)*comb(k-2,2)-comb(k-2,3) if k>=2 else 0
        t = ((-1)**a+phi*(comb(b,2)-a*b))%3
        check(t in (1,2))
        return t

    def choose(s,j):
        return prod(comb(x,y) for x,y in zip(s,j))

    rows = []
    for j in parts:
        if sum(j)<n-5:
            rows.append([(-1)**sum(s)*choose(s,j)%7 for s in parts]+[0])
    for s in parts:
        k = sum(s)
        t = sign(s)
        sc = tuple(x-y for x,y in zip(P,s))
        if s<sc:
            r = 0
            for i,a in enumerate(s):
                if a:
                    u = tuple(v-int(h==i) for h,v in enumerate(s))
                    if sign(u)!=t:
                        r += a
            scale = pow(2,5-2*r,7)
            rows.append([int(z==sc)-scale*int(z==s) for z in parts]+[0])
        if k<=1 or (k==2 and t==2):
            h = s[0] if k<=1 else 1
            rows.append([int(z==s) for z in parts]+[choose(P,s)*2**h%7])
    rank,bad = inconsistent(rows,len(parts))
    print(n,c,len(parts),len(rows),rank,bad)
    check(bad)


if __name__=='__main__':
    for case in [(11,6),(12,3),(12,6)]:
        verify(*case)
