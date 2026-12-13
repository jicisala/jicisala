"""Check the interpolation rows in counts.md and more12.md using exact fractions."""
from fractions import Fraction
from math import comb, prod


def row(m, target, ranks):
    return [Fraction(comb(m,target), comb(m,j)) *
            prod(Fraction(target-i,j-i) for i in ranks if i != j) for j in ranks]


def check(t):
    if not t:
        raise ArithmeticError("Unexpected interpolation result")


def check_sum(m, target, ranks, inputs, expected):
    weights = row(m, target, ranks)
    check(sum(a*b for a,b in zip(weights, inputs, strict=True)) == expected)


low = (0,1,2,10,11,12)
check(row(12,3,low) == [84,-28,7,1,-7,28])
check((6*66*(4-2**10)) % 7 == 1)
for x in range(4):
    for y in range(x,10,6):
        check((2**(3-x)-2**(9-y))%7 == 0)
check_sum(12,3,low,(1,14,89,1768,352,32),515)
through = (0,1,9,10,11)
check_sum(11,2,through,(6,64,555,116,11),331)
check_sum(11,2,through,(11,111,508,111,11),508)
check(2*331+10*508 == 3*1914)
print("Checked rank interpolation, vertex incidences and residue modulo seven.")
