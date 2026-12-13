"""Exact arithmetic for the degree-five height bound in eleven.md."""
from fractions import Fraction
from math import comb, prod


def check(condition):
    if not condition:
        raise ArithmeticError("Verification failed")


def weights(n, ranks):
    return {j: prod(Fraction(n-i, j-i) for i in ranks if i != j) for j in ranks}


w = weights(33, [0, 3, 11, 21, 29, 32])
check(sum(v for v in w.values() if v > 0) == Fraction(363, 182) < 2)
bounds = {}
for m in range(12, 33):
    w = weights(m, [0, 1, 2, 4, m//2+1, m-1])
    check({j for j, v in w.items() if v > 0} == {1, 4, m-1})
    bounds[m] = w[1] + 15*w[4] + 2047*w[m-1]
    if m == 12:
        check(w[11] == Fraction(40, 21))
check(max(bounds[m] for m in range(13, 33)) == Fraction(389961, 100) < 4095)
check(bounds[12] == Fraction(28855, 7))
check(bounds[12] - Fraction(40, 21)*Fraction(1024, 12) < 4095)

rows = [
    {0:-5670, 1:1820, 2:-378, 4:25, 7:-7, 10:70},
    {0:2268, 1:-630, 2:105, 5:-3, 10:63},
    {0:-252, 2:15, 5:-3, 9:90, 10:-567},
]
terms = [(i, j, c) for i, row in enumerate(rows) for j, c in row.items()]
for u in range(3):
    for v in range(6-u):
        check(sum(c*comb(2-u, i-u)*comb(10-v, j-v)
                  for i, j, c in terms if i >= u and j >= v) == 0)
fixed = sum(c*comb(2, i)*comb(10, j)*(2**(i+j)-1)
            for i, j, c in terms if (i, j) != (0, 10) and (i+j >= 11 or c > 0))
check(fixed == -43882 and rows[0][10] == 70 and fixed + 70*511 < 0)

w = weights(12, [0, 1, 2, 3, 10, 11])
check(list(w.values()) == [-3, 12, Fraction(-33, 2), Fraction(55, 7), Fraction(-33, 14), 3])
check(w[1] + 7*w[3] + w[10]*1023 + w[11]*2047 == Fraction(53153, 14) < 4095)
print("Verified degree-five height bound arithmetic.")
