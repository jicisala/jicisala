"""Full-column-rank checks for the layer argument over F_7."""
from math import comb
from quintets import inconsistent


def check(n, degree, layers):
    ranks = []
    for j in range(degree+1):
        width = degree+1-j
        rows = [[comb(s-j,i) for i in range(width)]+[0]
                for s in layers if j <= s <= n-j]
        rank,bad = inconsistent(rows,width)
        if bad or rank != width:
            raise ValueError((n,j,rank))
        ranks.append(rank)
    print(n,degree,ranks)


if __name__=='__main__':
    check(14,5,[0,1,2,3,6,9,12])
    check(23,8,[0,1,2,5,8,11,14,17,20,23])
