# Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""Exact finite bounds in extension.md. Also run odd77.py for the two-pass test."""
from math import comb
from oddwide import check, passes

for gap,a,R,H,K,t0 in ((5,140,100,29,43,27),(7,144,100,31,45,27),
                       (12,268,183,72,86,27),(25,358,228,90,131,81)):
    for i in range(K):
        for d in range(i+1):
            if H <= 31:
                u = (49,56 if d % 7 == 6 else 50)
            else:
                u = (49,98)
            check({t%3 for t in u} == {1,2})
            check(all(i+t <= R and 2*i+t <= a and comb(d+t,t) % 7 for t in u))
    check(K-(t0-1)//2 > H and 3*t0-1 > H and a-2*H >= t0)
    for delta in range(gap+1):
        T = 1
        while T <= delta+1:
            T *= 3
        L = 2*(T+1)+delta+5
        check(L <= H+1)
        check(delta+1 <= (13 if gap < 25 else 26))
    print("Checked gap through",gap,"for a >=",a,"and b < 2^81")
passes(181,[{i%6} for i in range(91)],90,27)
check(3**(2**(2-1)+2)==81)
print("Checked rank 26 and the common-base bound.")
