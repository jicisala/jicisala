# Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""Omitting all monochromatic triples. See mixedparity.md."""
from functools import lru_cache
from math import comb
from slopes import check, mate, values, all_rows, odds

from itertools import combinations
from collections import Counter,defaultdict

# Graphs are indexed by counts of edges avoiding each vertex.
E = list(combinations(range(5), 2))
graphs = defaultdict(list)
for g in range(1024):
    avoid = tuple(sum(1 for k,e in enumerate(E) if g>>k&1 and i not in e)
                  for i in range(5))
    graphs[avoid].append(g)


def states(red, odd):
    # Sort by degrees of the incorrect blue pairs. Incidence at a
    # blue vertex then fixes the counts on the triples through it.
    for miss in sorted(graphs):
        L = sum(miss)//3
        deg = tuple(L-d for d in miss)
        if tuple(sorted(deg)) != deg:
            continue
        through = tuple(((-1 if odd else 1)*(4*l+L-red))%7 for l in deg)
        N = sum(through)//3
        if sum(through) != 3*N or through not in graphs:
            continue
        yield L, N, tuple(zip(miss, [N-t for t in through]))


def cases():
    for D in (0,1):
        for R in range(11):
            for L,N,sh in states(R,1):
                if any(v==R for v,n,_ in states(L,D)):
                    yield D,R,L,N,sh


@lru_cache(None)
def lower(b,r,l,t,m):
    # b blues and r reds. l incorrect blue pairs, t exponent-one
    # pure triples, m exponent-three mixed triples.
    entries = [
        [values(0,0,0)],
        [values(1,0,0)]*b+[values(1,1,0)]*r,
        [values(2,2,0)]*l+[values(2,0,0)]*(comb(b,2)-l)+[values(2,1,1)]*(b*r),
        [values(3,1,0)]*t+[values(3,3,0)]*(comb(b,3)-t)+
        [values(3,3,2)]*m+[values(3,1,2)]*(comb(b,2)*r-m)
    ]
    return tuple(tuple(map(sum,zip(*row))) for row in entries)


@lru_cache(None)
def choices(b,r,l,t,m):
    d=lower(b,r,l,t,m)
    p,q=(sum((-1)**i*d[i][j] for i in range(4)) for j in (2,3))
    good=defaultdict(list)
    for row,(_,_,u,v) in all_rows(4,5):
        for x in range(6):
            _,_,a,c=values(5,x,odds(row))
            if (a-p-u)%63==0 and (c-q-v)%63==0:
                good[x].append(Counter(row))
    return good


all4=list(all_rows(4,15))


def six(D,L,N,m):
    d=lower(5,1,L,N,m)
    out=[]
    z=[sum((-1)**(i+1)*d[i][j] for i in range(4)) for j in (0,1)]
    p,q=(sum((-1)**i*(5-i)*d[i][j] for i in range(4)) for j in (2,3))
    table=defaultdict(list)
    for row,(u,v,_,_) in all_rows(5,6):
        for x in range(6):
            y=mate(6,x,odds(row))
            if y>4 or mate(4,y,0 if D else 4)!=x:continue
            f,g,a,c=values(6,x,odds(row))
            key=((u+z[0]-f)%63,(v+z[1]-g)%63,(a-p)%63,(c-q)%63)
            table[key].append((row,y))
    for row,raw in all4:
        for fifths,y in table.get(tuple(v%63 for v in raw),()):
            out.append((row,fifths,y))
    return out

def realizable(rows):
    left = [row.copy() for row in rows]
    edges = list(combinations(range(6), 2))

    def visit(k):
        if k == 15:
            return True
        i,j = edges[k]
        for x in range(5):
            if left[i][x] and left[j][x]:
                left[i][x] -= 1
                left[j][x] -= 1
                if visit(k+1):
                    return True
                left[i][x] += 1
                left[j][x] += 1
        return False

    return visit(0)


prefixes = [set() for _ in range(11)]
for avoid in graphs:
    m = sum(avoid)//3
    for k in range(6):
        prefixes[m].add(avoid[:k])


def labeled(fours, fives, shifts, L, N, m):
    # Match one row per omitted point. The first row omits the red.
    def go(xs, unused, rows, counts, prev=None):
        if not xs:
            check(sum(counts) == 3*m and counts in graphs and not unused)
            return realizable(rows)
        k = len(counts)
        l,t = shifts[k]
        for d in range(max(0,m-4), min(6,m)+1):
            if counts+(d,) not in prefixes[m]:
                continue
            for a in sorted(set(xs)):
                for row in choices(4,1,l,t,d)[a]:
                    if row <= unused:
                        sig = (d,a,tuple(sorted(row.elements())))
                        if prev and shifts[k]==shifts[k-1] and sig<prev:
                            continue
                        more = list(xs)
                        more.remove(a)
                        if go(more, unused-row, rows+[row], counts+(d,), sig):
                            return True
        return False

    for x in sorted(set(fives)):
        for a in choices(5,0,L,N,0)[x]:
            left = Counter(fours+fours)
            if a <= left:
                more = list(fives)
                more.remove(x)
                if go(more, left-a, [a], ()):
                    return True
    return False


def main():
    rows = list(cases())
    check(len(rows)==19)
    final = {}
    for D,R,L,N,shifts in rows:
        count = 0
        targets = set()
        for m in range(11):
            records = six(D,L,N,m)
            count += len(records)
            for f,a,y in records:
                if y not in targets and labeled(f,a,shifts,L,N,m):
                    targets.add(y)
        print(D,R,L,N,count,sorted(targets),flush=True)
        if D:
            check((R,L,N) not in final)
            final[R,L,N] = targets
        else:
            check(count==0)
    check(len(final)==8)
    for (R,L,N),targets in final.items():
        for (r,l,n),reverse in final.items():
            if (R,L)!=(l,r):
                continue
            def allowed(total, num, other):
                return any(all(4-x in other for x in row)
                           for rows in choices(5,0,total,num,0).values()
                           for row in rows)
            check(not (allowed(L,N,reverse) and allowed(l,n,targets)))
    print("No two orientations agree.")


if __name__=="__main__":
    main()
