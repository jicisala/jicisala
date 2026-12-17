# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Optimal cell counts for tails.md. Python 3.10+, standard library only."""
from itertools import combinations
from math import comb


def check(test):
    if not test:
        raise ArithmeticError("failed check")


def order(n, high_first=False):
    return sorted(range(n+1), key=lambda i: (comb(n,i), -i if high_first else i))


def triangle(a,b):
    x,y = sorted(comb(a,i) for i in range(a+1)), sorted(comb(b,j) for j in range(b+1))
    for s in range(1,b+1):
        y[s] += y[s-1]
    return sum(z*y[b-r] for r,z in enumerate(x))


def simultaneous(a,b):
    red = order(a)
    blue = order(b, b % 2 == 1)
    u = b//2
    failures = set(range(u,-1,-2)) | set(range(u+a+1,a+b+1,2))
    sign = (-1)**u
    for k in range(a+b+1):
        w = sign
        for j in range(1,a):
            w *= 2*(k-u-j)-1
        if a%2:
            w = -w
        check(((-1)**k*w < 0) == (k in failures))
    total = 0
    for r,i in enumerate(red):
        for s,j in enumerate(blue):
            if i+j in failures or r+s<=a:
                check(r+s<=b)
                total += comb(a,i)*comb(b,j)
    check(sum(comb(a+b,t) for t in failures) ==
          (1+b%2)*sum(comb(a+b-b%2,t) for t in range(u+1)))
    return total


def runs(seq):
    if not seq:
        return 0
    return 1 + sum((x^y)&1 for x,y in zip(seq,seq[1:]))


def costs(n, nodes, delta):
    """For each run limit h, minimum cost with h+delta omissions allowed."""
    nodes = sorted(nodes)
    weights = [comb(n,y) for y in nodes]
    # (omission count, parity runs, last parity) -> best omitted weight
    state = {(0,0,-1):0}
    for y,w in zip(nodes,weights):
        nxt = state.copy()
        p = y&1
        for (c,h,t),z in state.items():
            key = (c+1,h+(p!=t),p)
            nxt[key] = max(nxt.get(key,-1),z+w)
        state = nxt
    ans = [0]*(len(nodes)+1)
    for (c,h,t),z in state.items():
        k = max(h,c-delta)
        ans[k] = max(ans[k],z)
    for i in range(len(nodes)):
        ans[i+1] = max(ans[i+1],ans[i])
    return [sum(weights)-z for z in ans]


def peel(a,b,reverse_r=False,reverse_s=False):
    red,blue = order(a,reverse_r),order(b,reverse_s)
    delta = b-a
    # q[s][k] = remaining blue test cost for limit k after s columns
    q = [costs(b,blue[s:],delta) for s in range(b+1)]
    dp = [[0]*(b+2) for _ in range(a+2)]
    steps = {}
    for r in range(a,-1,-1):
        col = costs(a,red[r:],delta)
        for s in range(b,-1,-1):
            row_cost = comb(a,red[r])*q[s][min(r,len(q[s])-1)]
            col_cost = comb(b,blue[s])*col[min(max(s-delta,0),len(col)-1)]
            x = row_cost + dp[r+1][s]
            y = col_cost + dp[r][s+1]
            dp[r][s] = min(x,y)
            steps[r,s] = "R" if x <= y else "B"
    r = s = 0
    path = ""
    while r<=a and s<=b:
        c = steps[r,s]
        path += c
        r += c=="R"
        s += c=="B"
    rows = sum(comb(a,red[r])*q[0][r] for r in range(a+1))
    check(dp[0][0] <= rows <= triangle(a,b))
    if a==b:
        check(dp[0][0] == triangle(a,b))
    return rows, dp[0][0], path


def exhaustive():
    for n in range(1,9):
        for cut in range(n+1):
            nodes = sorted(order(n)[cut:])
            for delta in range(4):
                for h,cost in enumerate(costs(n,nodes,delta)):
                    def brute():
                        for k in range(min(len(nodes),h+delta)+1):
                            for omitted in combinations(nodes,k):
                                if runs(omitted)<=h:
                                    yield sum(comb(n,y) for y in nodes if y not in omitted)
                    check(cost == min(brute()))


if __name__ == "__main__":
    exhaustive()
    print("a b triangle sign rows mixed path")
    for a,b,x,y,z,t in [(8,9,10406,10406,9082,8780),
                        (10,10,40288,40288,40288,40288),
                        (10,12,215671,163507,168679,163621),
                        (12,15,4236382,2476822,3244821,3186466),
                        (15,20,593193595,312535525,440583500,423355483)]:
        rows,mixed,path = peel(a,b)
        check((x,y,z,t) == (triangle(a,b),simultaneous(a,b),rows,mixed))
        print(a,b,x,y,z,t,path)
    for a in range(1,20):
        for b in range(a,30):
            check(simultaneous(a,b)<=triangle(a,b))
    for n,x,p in ((50,554,9),(100,832,15),(500,135,60),(1000,148,117)):
        t=triangle(n,n)
        check(t*10**p < x*2**(2*n))
        print(n, t/2**(2*n))
