"""Arithmetic checks for thirteen29.md, Python 3.10+."""
from fractions import Fraction as F
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError("thirteen-red check failed")


for d in range(14):
    t = next(j for j in (1,2,4,8,16) if d & j == 0)
    check(t <= d+1 and comb(d+t,t)%2 == 1)
    k = 13+t
    check(k%6 >= 2 and (k > 16 or (29-k)%6 >= 2))

for t in (1,2,3):
    z = F(1,8**t)
    m = (1-z)*(8-z)
    pos = (1-z)/7
    check(m == (1-z)**2 + 49*pos)
    check(8**(t-1)*m == (1-z)**2/z + 49*pos/8)
ratio = F(2**8 * comb(10,8),comb(13,8))
check(ratio == F(1280,143) and ratio > 8)

pairs = {(u,v-w) for u in range(1,15) for v in range(17) for w in (0,1)
         if (7*u+2*(v-w))%63==0}
check(pairs == {(5,14),(7,7),(9,0),(14,14)})
profiles = {(s,t,16-e-s-t,e) for e in range(17) for s in range(17-e)
            for t in range(17-e-s)
            if 4*s+2*t==24+5*e and (e>0 or s<=2)}
check(profiles == {(s,offset-2*s,16-e+s-offset,e)
                   for e,offset,lo,hi in ((0,12,0,2),(2,17,3,8),(4,22,10,11))
                   for s in range(lo,hi+1)})
print("Lowest-zero-bit checks 14, boundary ratio", ratio,
      "extension profiles",len(profiles))
