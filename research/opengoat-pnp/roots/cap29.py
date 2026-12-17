"""Arithmetic checks for cap29.md. Python 3.10+, no dependencies."""
from itertools import product
from math import comb, gcd

def check(condition):
    if not condition:
        raise ArithmeticError("cap 29 verification failed")

c = lambda k: 2**(29-k)-2**k
check(gcd(63,c(10))==7 and c(11)%7 and c(13)%7==0)
check([j for j in range(12) if comb(13-j,2)%7==0]==[5,6])
check([j for j in (5,6) if (19-j)%7==0]==[5])
check([comb(18-j,7)%7 for j in range(6)]==[2]*5+[1])
check([(comb(r,7)-1)%7 for r in (4,11,18,25)]==[6,0,1,2])
check([d for d in range(11) if (d+1)%3==0]==[2,5,8])
check(comb(17,3)%3!=0)
check([comb(19-j,9)%3 for j in range(3)]==[2,2,1])
check([comb(r,3)%3 for r in (4,7,10)]==[1,2,0])
for a,b in product((1,2),repeat=2):
    check({0,a,b,(a+b)%3}==set(range(3)))
print("Pair differences, transfer and affine ranges verified")

unit=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
vectors = [x for x in product(range(3),repeat=3) if sum(x)%3<2]
for x in vectors:
    check(len(set(x))==3 or any(tuple((v-a)%3 for v in x) in unit for a in range(3)))
def pair_values(x,y,w):
    return {(w+sum(x)+sum(y)-x[j]-y[j])%3 for j in range(3)}
for i,x in enumerate(unit):
    for j,y in enumerate(unit):
        allowed=[w for w in range(3) if 2 not in pair_values(x,y,w)]
        want=[0,1] if i==j==0 else [0] if i*j==0 else [1] if i==j else [2]
        check(allowed==want)
perms = [x for x in vectors if len(set(x))==3]
check(len(perms)==6)
for x,y,z in product(perms,repeat=3):
    check(any(len(pair_values(a,b,0))==3 for a,b in ((x,y),(x,z),(y,z))))
for x in perms:
    check(len(pair_values(x,unit[0],0))==3)
print("All",len(vectors),"anchor vectors verified")

def marked(u):return comb(u,2)%3
def inside(u):
    return (u*marked(u-1) if u else 0)+(11-u)*marked(u)
check([u for u in range(12) if inside(u)%9==0]==[0,1,2,4,7,9,10,11])
def sizes(h,r):
    return range(max(0,h+r-29),min(h,r)+1)
candidates=[h for h in range(30)
            if any(marked(u) for u in sizes(h,10))
            and all(not marked(u) for u in sizes(h,28))
            and all(inside(u)%9==0 for u in sizes(h,11))]
check(not candidates)
print("Surviving clique sizes", candidates)
