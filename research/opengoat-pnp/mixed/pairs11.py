"""Exact integer checks for caps (5,6) on eleven coordinates, given pair agreement."""
from itertools import product
import json
from math import comb
from pathlib import Path

SCALE = 10**14
FINAL = {2: 11, 5: 9, 8: 8, 11: 8}


def check(condition):
    if not condition:
        raise ValueError("Pair certificate failed")


def functions(k, x, y):
    f, fc = 2**x, 2**y
    g, gc = 2**(k-x), 2**(11-k-y)
    r, t = f+fc, g-gc
    return f, g, f*f, r*r, r*f, r*t, t*f, r*g


def system(p, bound):
    groups = list(product(range(p+1), range(12-p)))
    states = []
    for i, j in groups:
        k = i+j
        if k > 5:
            continue
        for x in range(k+1):
            if k <= 2 and x != i:
                continue
            for y in range(min(11-k, bound)+1):
                if (x+y) % 2 == 0:
                    continue
                if k <= 3:
                    odd = 0 if k <= 1 else i if k == 2 else i*j
                    r = k-odd if x % 2 else odd
                    if (y-x-5+2*r) % 6:
                        continue
                states.append((i, j, x, y))
    rows, rhs = [], []
    for a, b in groups:
        if a+b <= 5:
            rows.append([int((i,j) == (a,b)) for i,j,x,y in states])
            rhs.append(comb(p,a)*comb(11-p,b))
    values = [(functions(i+j,x,y), functions(11-i-j,y,x)) for i,j,x,y in states]
    for a, b in groups:
        if a+b > 5:
            continue
        factors = [((-1)**(i+j)*comb(i,a)*comb(j,b),
                    (-1)**(11-i-j)*comb(p-i,a)*comb(11-p-j,b)) for i,j,x,y in states]
        for d, degree in enumerate((5,6,10,8,9,9,10,10)):
            if degree+a+b >= 11:
                continue
            row = [s*u[d]+t*v[d] for (s,t),(u,v) in zip(factors,values)]
            if any(row):
                rows.append(row)
                rhs.append(0)
    cost = [int(x != i or y != 5-i) if bound == FINAL[p] else int(y == bound)
            for i,j,x,y in states]
    return rows, rhs, cost


def certificate(rows, rhs, cost, w):
    check(len(rows) == len(w) and all(type(x) is int for x in w))
    def dot(v):
        return sum(a*b for a,b in zip(v,w,strict=True))
    loss = min(dot(v)-SCALE*c for v,c in zip(zip(*rows),cost,strict=True))
    return dot(rhs)-1024*loss


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    for p in FINAL:
        for bound in range(11,FINAL[p]-1,-1):
            w = data[f"{p},{bound}"]
            value = certificate(*system(p,bound),w)
            if bound == FINAL[p] and p != 5:
                check(value < 0)
            else:
                check(0 <= value < SCALE)
            print(p, bound, value)
    print("Every table agreeing on pairs splits. Scale", SCALE)
