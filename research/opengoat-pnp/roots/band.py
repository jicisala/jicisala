# Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""Arithmetic for band.md. Run under Python 3.10+ with oddwide.py."""
from math import comb
from oddwide import check, passes


def parameters():
    for a,R,H,K,t0,width in ((140,100,29,43,27,2), (358,228,90,131,81,8),
                              (660,379,241,282,81,26)):
        for d in range(K):
            for residue in (1,2):
                check(any(u%3==residue and 2*(K-1)+u<=a and K-1+u<=R
                          and comb(d+u,u)%7 for u in (1,2,7,14,49,50,56,98)))
        check(K-(t0-1)//2>H and 3*t0-1>H and a-2*H>=t0)
        check(a>=19*(width+1) and 82*(width+1)<2*3**7)
        limit = 0
        for q in range(1,width+1):
            for delta in range(width-q+1):
                T = 1
                while T<=delta+q:
                    T *= 3
                L = 3*(T+q)+delta+3*q+2
                check(L<=H+1)
                limit=max(limit,L)
        print("minimum a",a,"maximum q+delta",width,"largest L",limit)
    passes(181,[{i%6} for i in range(91)],90,27)
    print("Valuation test through rank 26 passed.")


def v(n):
    check(n>0)
    j = 0
    while n%3 == 0:
        j += 1
        n //= 3
    return j


def matrices():
    cases = 0
    for t in (3,9,27,81):
        for s in range(1,min(t,10)):
            for r in range(s+1,101):
                for l in range(s+1):
                    check(comb(t+l,l)%3)
                    row = []
                    for i in range(s+1):
                        h = r-i
                        scale = comb(h+t-1,t)
                        check(v(scale)==v((h-1)//t+1))
                        entry = comb(h+t+l-1,l)
                        check(comb(t+l,l)*comb(h+t+l-1,t+l) == entry*scale)
                        row.append(entry)
                    # Successive forward differences of the row in i.
                    for j in range(l+1):
                        if j==l:
                            check(all(z==(-1)**l for z in row))
                        row = [y-x for x,y in zip(row,row[1:])]
                cases += 1
    print("Column scaling and finite differences checked on",cases,"matrices.")


def deletions():
    for m in range(1,28):
        for s in range(m+1):
            d = s+1
            for r in range(1,30):
                def operator(n):
                    return sum((-1)**(d-i)*comb(r+d-i-1,d-i)*comb(n,i)
                               for i in range(d+1))
                check(operator(m+r)==comb(m,d))
                check(all(operator(r+j)==0 for j in range(s+1)))
    print("Deletion recurrence samples passed.")


if __name__=="__main__":
    parameters()
    matrices()
    deletions()
    a = 1000
    q = 26
    R = 379
    total = sum(comb(2*a,n) for n in range(a-q,a))
    tested = sum(comb(a,i)*comb(a,n-i) for n in range(a-q,a) for i in range(R+1))
    check(tested*10**20 < total)
    print("Combined tested fraction on sizes 974 to 999",tested/total)
