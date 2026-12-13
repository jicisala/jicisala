"""At least ten active all-blue four-sets, if there is any. Python >= 3.10."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
import subprocess
import sys
from blue4 import subs, valid


Q = subs(8,4)
B = (15,51,85,105,150,170,204,240)
T = subs(8,3)
P = subs(8,2)
ALL = (1 << 70)-1


def table(j):
    return [sum(1 << i for i,q in enumerate(Q) if q & y == q) for y in subs(8,j)]


F, S, V = map(table, (5,6,7))


def covers(k):
    def go(h, allowed, left):
        # Each violation needs a further edge in that six-set.
        bad = [c & allowed for c in S if (c & h).bit_count() % 3 == 1]
        if not left:
            if not bad and all((h & c).bit_count() % 3 != 2 for c in V):
                yield h
            return
        if len(bad) > 6*left:
            return
        bits = min(bad,key=int.bit_count) if bad else allowed
        while bits:
            b = bits & -bits
            # The first chosen edge in the selected list determines the branch.
            allowed ^= b
            bits -= b
            yield from go(h | b,allowed,left-1)

    for a in [0b00110011,0b00010111]:
        h = 1 | (1 << Q.index(a))
        yield from go(h,ALL ^ h,k-2)


def weights(h):
    n = h.bit_count()
    ids = [1 << i for i in range(70) if h >> i & 1]
    for k in range(n+1):
        if not valid(8,n-k,k):
            continue
        for W in combinations(ids,k):
            w = sum(W)
            if all(valid(7,(c & h & ~w).bit_count(),(c & w).bit_count()) for c in V):
                yield w


def possible(h,w):
    # Gaussian elimination for the layer-five values, then enumerate free entries.
    active = [j for j,x in enumerate(F) if (h & x).bit_count() % 3]
    domains = [(1,2,4) if (h & F[j]).bit_count() % 3 == 1 else (3,5,6)
               for j in active]
    n = len(active)
    A = [[int(subs(8,6)[i] & subs(8,5)[j] == subs(8,5)[j]) for j in active]
         + [((h & c).bit_count()+3*(w & c).bit_count()) % 7] for i,c in enumerate(S)]
    pivots = []
    for j in range(n):
        r = len(pivots)
        k = next((u for u in range(r,len(A)) if A[u][j]),None)
        if k is None:
            continue
        A[k],A[r] = A[r],A[k]
        pivots.append(j)
        A[r] = [x*pow(A[r][j],-1,7) % 7 for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][j]:
                A[i] = [(x-A[i][j]*y) % 7 for x,y in zip(A[i],A[r])]
    if any(row[-1] for row in A[len(pivots):]):
        return False
    free = [j for j in range(n) if j not in pivots]
    for z in product(*(domains[j] for j in free)):
        if all((row[-1]-sum(row[j]*v for j,v in zip(free,z))) % 7 in domains[p]
               for row,p in zip(A,pivots)):
            return True
    return False


def image_of(x,g):
    return sum(1 << v for i,v in enumerate(g) if x >> i & 1)


def supports():
    survivors = set()
    expected = [(3,0,0),(1,0,0),(46,0,0),(16,0,0),(348,432,96),(904,132,0)]
    for k in range(4,10):
        a = b = c = 0
        for h in covers(k):
            a += 1
            for w in weights(h):
                b += 1
                if possible(h,w):
                    c += 1
                    survivors.add(tuple(Q[i] for i in range(70) if h >> i & 1))
        print(k,a,b,c)
        if (a,b,c) != expected[k-4]:
            raise ValueError("unexpected support count")
    print('supports',len(survivors))
    if len(survivors) != 4:
        raise ValueError('unexpected survivor count')
    group = []
    for g in permutations(range(8)):
        x = tuple(sorted(image_of(e,g) for e in B))
        survivors.discard(x)
        if x == B:
            group.append(g)
    if survivors or len(group) != 192:
        raise ValueError("unhandled blue support")
    return group


def call(exe,mode,data=""):
    out = subprocess.run([exe,mode],input=data,text=True,capture_output=True,check=True)
    lines = out.stdout.splitlines()
    if not lines or lines.pop() != 'done':
        raise ValueError("incomplete enumeration")
    return lines


def orbits(exe,group):
    U = set(map(int,call(exe,'single')))
    print('one-red families',len(U))
    if len(U) != 6248:
        raise ValueError("unexpected single-red count")
    maps = [[1 << T.index(image_of(v,g)) for v in T] for g in group]
    rows = []
    while U:
        x = min(U)
        a = sorted({sum(v for i,v in enumerate(g) if x >> i & 1) for g in maps})
        if not set(a) <= U or x not in a:
            raise ValueError("incomplete orbit")
        U.difference_update(a)
        rows.append(a)
    return sorted(rows,key=lambda r:(len(r),r[0]))


def finish(exe,rows):
    print('orbits',len(rows))
    data = str(len(rows))+'\n'+''.join(str(len(a))+' '+' '.join(map(str,a))+'\n' for a in rows)
    lines = call(exe,'pair',data)
    records = defaultdict(list)
    for line in lines:
        x,u,g = map(int,line.split())
        records[x].append((u,g))
    print('records',len(lines))
    if len(rows) != 76 or len(lines) != 29:
        raise ValueError("unexpected orbit or record count")
    count = 0
    for x,L in records.items():
        for C in combinations_with_replacement(L,4):
            if any(((x >> i & 1)+sum(y >> i & 1 for y,_ in C)
                    -sum((v & z) == v for z in B)) % 3 for i,v in enumerate(T)):
                continue
            count += 1
            if all((sum(g >> i & 1 for _,g in C)
                    -sum(x >> j & 1 for j,z in enumerate(T) if z & v == v)) % 3
                   == 0 for i,v in enumerate(P)):
                raise ValueError("compatible extension survived")
    if count != 64:
        raise ValueError("unexpected blue triple count")
    print('blue triple tests',count,'all tests',0)


if __name__ == "__main__":
    group = supports()
    finish(sys.argv[1],orbits(sys.argv[1],group))
