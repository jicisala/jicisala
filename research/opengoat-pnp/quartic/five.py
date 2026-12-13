"""Small arithmetic checks for the quintic local-pair theorem."""
from itertools import combinations, product
from math import comb


def check(condition):
    if not condition:
        raise ValueError("arithmetic check failed")


for k in range(6):
    values = {2**r-2**s for r in range(1,k+2) for s in range(k+3)
              if (r-s)%6 == 0}
    check(values == ({0} if k < 5 else {-126,0,63}))
check(sum(comb(5,i)*(1 if i%2 else -2**i) for i in range(6)) == -105)
tops = [(x,y,(2**(y+1)-2**x)//63) for x in (5,11) for y in range(12)
        if y+1 > x and (y+1-x)%6 == 0]
check(tops == [(5,10,32)])
for x in range(12):
    for y in range(12):
        p = 2**(y+1)-2**x
        if 0 < p <= 63*32 and p%63 == 0:
            check(p//63 == 2**x and 2**y == 32*(p//63))
for k,odd,want in [(1,0,[{32},{16}]),(2,2,[{2},{1},{8}])]:
    for x in range(k+1):
        r = k-odd if x%2 else odd
        check({2**y for y in range(6) if (y-x-5+2*r)%6 == 0} == want[x])
for d in range(1,6):
    check(8*(2*d-1)-16*(d-1) == 8)
    check({(a,b,c) for a,b,c in product(range(2*d), repeat=3)
           if 6*a+7*b+8*c == 8} == {(0,0,1)})
    check((2**d >= 32) == (d == 5))
edges = [frozenset(2*i+v for i,v in enumerate(bits))
         for bits in product(range(2),repeat=5)]
K,L = edges[0],edges[-1]
total = 0
for k in range(6):
    for t in combinations(L,k):
        q = sum(e <= K.union(t) for e in edges)
        check(q == 2**k)
        total += (-1)**(5-k)*32*q
check(total == 32 and total != 63)
print("Quintic pair arithmetic verified, including all 32 subsets of the opposite edge.")
