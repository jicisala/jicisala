# Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""Sample exact comparisons for redgap.md, using only the standard library."""
from fractions import Fraction as Q
from math import comb, factorial, prod


def check(ok):
    if not ok:
        raise ArithmeticError("failed comparison")


check(10**10 < 26*9**9)
check(39936*5**8 < 19**8)
check(39936 == 3 * 2**8 * 2 * 26)
for m in range(1, 26):
    a, c, D = 19*m, 18*m+1, 8*m
    nodes = range(D,D+m)
    rho = {i:Q(comb(a+1,c),comb(a+i,c)) for i in nodes}
    check(rho[D] <= Q(5,19)**(D-1))
    check(all(2**i*rho[i] <= 2**D*rho[D] for i in nodes))
    check(10*comb(10*m-2,m-1) <= comb(10*m,m) <= 26**m)
    total = Q(0)
    for r in range(m):
        j = a-r
        weight = Q(0)
        for i in nodes:
            L = Q(prod(l+r for l in nodes if l!=i),factorial(i-D)*factorial(D+m-1-i))
            ratio = Q(comb(a+1,j)*comb(j,c),comb(a+i,c))
            check(ratio == comb(m,r+1)*rho[i])
            weight += L
            total += 2**(i+r+1)*ratio*L
        check(weight <= 2**(m-1)*comb(10*m-2,m-1))
    check(total <= Q(19,100)*(39936*Q(5,19)**8)**m < 1)
print("Scalar bounds and 25 interpolation checks passed.")
