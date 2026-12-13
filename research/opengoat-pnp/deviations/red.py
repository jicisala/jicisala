"""All-red faces in the exact ten-bit (4,6) problem. See quartic.md."""
from collections import defaultdict
from functools import cache


@cache
def candidates(k,lo,hi):
    # For each possible R, retain the interval of possible parities.
    values = defaultdict(set)
    for j in range(lo,hi+1):
        for x in range(min(6,k)+1):
            r = j if x%2==0 else k-j
            for y in range((x+4-2*r)%6, min(10-k,6)+1, 6):
                values[(2**x-2**y)//3].add(x%2)
    return {v:(min(ps),max(ps)) for v,ps in values.items()}


def check_face(n,odd):
    N = 1 << n
    weights = [s.bit_count() for s in range(N)]
    pred = [[s^(1<<i) for i in range(n) if s>>i&1] for s in range(N)]
    lower = [[t for t in range(s) if t&s==t and weights[t]<=3]
             for s in range(N)]
    coef,lo,hi = [0]*N,[0]*N,[0]*N
    visits = [0]*(N+1)

    def visit(s):
        visits[s] += 1
        if s==N:
            raise ValueError('Surviving all-red face')
        k = weights[s]
        v = sum(coef[t] for t in lower[s])
        if k<=2:
            value = (-5,-2,-10 if s in odd else 0)[k]
            lo[s] = hi[s] = int(k==1 or s in odd)
            coef[s] = value-v
            visit(s+1)
            return
        if k>3 and abs(v)>21:
            return
        choices = candidates(k,sum(lo[t] for t in pred[s]),
                                sum(hi[t] for t in pred[s]))
        if k==3:
            for r,interval in choices.items():
                lo[s],hi[s] = interval
                coef[s] = r-v
                visit(s+1)
        elif v in choices:
            lo[s],hi[s] = choices[v]
            coef[s] = 0
            visit(s+1)

    visit(0)
    print(n,len(odd),[visits[1<<k] for k in range(4,n+1)])


if __name__=='__main__':
    check_face(6,set())
    check_face(6,{3})
    check_face(7,{3,12,48})
