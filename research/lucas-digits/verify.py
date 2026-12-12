"""Independent exact checks of a two-binomial maximum against Lucas digits."""
from math import comb, isqrt
import re

def digits(n):
    lucas = [2, 1, 3]
    while lucas[-1] <= n:
        lucas.append(sum(lucas[-2:]))
    terms = []
    for i in [*range(len(lucas)-1,1,-1),0,1]:
        if lucas[i] <= n:
            n -= lucas[i]
            terms.append(i)
    assert n == 0
    return ''.join('01'[i in terms] for i in range(max(terms),-1,-1))

def criterion(n):
    return re.search(r'(?:1|1010(?:0010)*)$', digits(n)) is not None

def flags(n):
    y = (n+1)**2
    d = isqrt(y//5)
    d -= (n+1-d)%2
    val = 5*d*d+8*d+4
    return y < val, y == val

def check():
    limit = 200_000
    ties = set()
    a,b = 0,1
    for t in range(40):
        if t%4 == 3:
            ties.add(a-1)
        a,b = b,a+b
    for n in range(1, limit+1):
        non, tie = flags(n)
        assert non == criterion(n) and tie == (n in ties), n
        if n <= 140:
            pairs = [(comb(i,j)*comb(n-j,n-i), (n-i+j)%2)
                     for i in range(n+1) for j in range(i+1)]
            val = max(pairs)[0]
            assert non == (isqrt(val)**2 != val), n
            assert tie == (len({m for v,m in pairs if v==val}) == 2), n
    print('OK: direct maxima 1..140; exact window, ties and digits 1..200000')

if __name__ == '__main__':
    check()
