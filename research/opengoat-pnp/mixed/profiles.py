"""Certificates and exact enumeration of triple populations at caps (5,7)."""
from itertools import product
import json
from pathlib import Path
from more12 import SCALE, certificate, cube, preliminary, test

# In the order (i,x,y), discard the four standard states.
A,B,tags = cube(5,5,2)
indices = [j for j,(s,x,y) in enumerate(tags)
           if sum(s)==3 and (x!=s[2] or y!=5-s[2])]
states = [(tags[j][0][2],tags[j][1],tags[j][2]) for j in indices]
I = [i for i,x,y in states]
f = [2**x-2**i for i,x,y in states]
fc = [2**y-2**(5-i) for i,x,y in states]
g = [2**(3-x)-2**(3-i) for i,x,y in states]
gc = [2**(9-y)-2**(4+i) for i,x,y in states]
R = [(a+b)//3 for a,b in zip(f,fc)]
P = [(g[j]+gc[j]+5*(f[j]+fc[j]))//9 for j in range(24)]
flip = [(x-i)%2 for i,x,y in states]
caps = (5,7,9,2,12,1, 12,2,87,0,5,3, 12,1,64,0,5,3, 7,5,2,10,1,0)
blocks = ((0,19),(1,20),(2,21),(3,22),(5,),(6,12),(7,13),(10,16),(11,17))
bounds = (6,7,16,2,1,12,2,5,3)
swaps = (4,8,14,18)


def dot(v,w):
    return sum(a*b for a,b in zip(v,w,strict=True))


def tests():
    yield from preliminary(5,5,1)
    for m in (1,2):
        C = cube(5,5,1,(m,2-m),lambda s,x,y:s!=(m,2-m,0,0) or x+y!=5)
        yield test(f'pair {m}',C)
    def bound(name,fn,limit):
        c = [0]*len(tags)
        for l,j in enumerate(indices):
            c[j] = int(fn(l))
        return name,A,B,c,limit
    for j,b in enumerate(caps):
        if j==21:
            continue  # Only ten all-red triples.
        yield bound(f'state {j}',lambda l:l==j,b+1)
    for j,b in enumerate(blocks):
        yield bound(f'block {j}',lambda l:l in b,bounds[j]+1)
    yield bound('nonzero',lambda l:P[l]>0,23)
    yield bound('high',lambda l:states[l][2]>=6,8)
    yield bound('low',lambda l:states[l][2]<=1,17)
    yield bound('score',lambda l:P[l],298)


def aggregates():
    # Changes in the three scalar statistics on a representative of each block.
    D = [(fc[b[0]]+4*f[b[0]])//9 for b in blocks]
    H = [(g[b[0]]+f[b[0]])//3 for b in blocks]
    C = [P[b[0]] for b in blocks]
    # Enumerate low and high states separately and join on the first statistic.
    low,high = (0,2,5,7),(1,3,4,6,8)
    def parts(indices,m):
        for counts in product(*(range(bounds[j]+1) for j in indices)):
            if sum(counts)>m:
                continue
            z = [0]*9
            for j,v in zip(indices,counts):
                z[j] = v
            yield z
    buckets = {}
    for z in parts(high,7):
        buckets.setdefault(-dot(D,z),[]).append(z)
    for t in parts(low,16):
        for u in buckets.get(dot(D,t),()):
            w = tuple(a+b for a,b in zip(t,u))
            if 0<sum(w)<=22 and dot(H,w)%7==0 and dot(C,w)%7==0 and dot(C,w)<=297:
                yield w


def triples(w):
    options = [range(max(0,m-caps[b[1]]),min(m,caps[b[0]])+1)
               if len(b)==2 else (m,) for b,m in zip(blocks,w)]
    for counts in product(*options):
        z = [0]*24
        for b,m,t in zip(blocks,w,counts):
            z[b[0]] = t
            if len(b)==2:
                z[b[1]] = m-t
        u = dot(f,z)
        v = sum(i*r*c for i,r,c in zip(I,R,z))
        for a in range(caps[4]+1):
            for d in range(caps[18]+1):
                z[4],z[18] = a,d
                b2,c2 = -v-2*u-14*a-7*d, -v-u-7*a-14*d
                if b2%2 or c2%2:
                    continue
                z[8],z[14] = b2//2,c2//2
                if not (0<=z[8]<=caps[8] and 0<=z[14]<=caps[14]):
                    continue
                if any(sum(z[6*q:6*q+6])>m for q,m in enumerate((35,105,70,10))):
                    continue
                O = [dot(flip[t:t+6],z[t:t+6]) for t in range(0,24,6)]
                if O[1]%3 or O[2]%3 or (O[0]-O[3])%3:
                    continue
                yield tuple(z)


if __name__=='__main__':
    weights = json.loads(Path(__file__).with_suffix('.json').read_text())
    for name,M,b,c,limit in tests():
        if certificate(M,b,c,weights[name])>=limit*SCALE:
            raise ValueError(name)
    n = 0
    all_counts = []
    for w in sorted(aggregates()):
        counts = list(triples(w))
        if counts:
            n += 1
            print(w,len(counts))
            all_counts.extend(counts)
    print('Aggregates',n,'populations',len(all_counts))
    print('Range of numbers of exceptional triples',
          min(map(sum,all_counts)),max(map(sum,all_counts)))
