"""Four red singletons and all six red pairs odd. Standard library only."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

A = frozenset(range(4))
E = [frozenset(x) for x in combinations(A, 2)]
D = [frozenset(x) for x in combinations(A, 3)]
inside = [[i for i, e in enumerate(E) if e < t] for t in D]


@lru_cache(None)
def states(k, j):
    # Store F, R and the parity of h.
    return [(2**x, (2**x-2**y)//3, x % 2)
            for x in range(k+1) for y in range(9)
            if (y-x-4+2*(k-j if x % 2 else j)) % 6 == 0]


def bases():
    for w in combinations_with_replacement(states(3, 3), 4):
        r = 57 + sum(q[1] for q in w)
        for a in states(4, sum(q[2] for q in w)):
            if a[1] != r:
                continue
            fa = a[0]-sum(q[0] for q in w)+5
            goal = [3*(q[1]+29)-2*(q[0]-1)-fa for q in w]
            yield w, a, goal


@lru_cache(None)
def extensions(t, u, v, w):
    # Red triple t, and its three red pairs with a blue bit added.
    j = t[2]+u[2]+v[2]+w[2]
    r = t[1]+u[1]+v[1]+w[1]+30
    return [(f-t[0], parity) for f, value, parity in states(4, j) if value == r]


def columns(w, a):
    for row in product(states(3, 3), repeat=6):
        choices = []
        for t, indices in zip(w, inside):
            options = extensions(t, *(row[i] for i in indices))
            if not options:
                break
            choices.append(options)
        if len(choices) < 4:
            continue
        r = a[1]+sum(q[1]+10 for q in row)
        df = [q[0]-2 for q in row]
        for z in product(*choices):
            j = a[2]+sum(q[1] for q in z)
            f = a[0]+sum(q[0] for q in z)-sum(df)
            if any(x == f and value == r for x, value, _ in states(5, j)):
                yield [q[0]-sum(df[i] for i in indices)
                       for q, indices in zip(z, inside)]


if __name__ == "__main__":
    counts = []
    for w, a, goal in bases():
        rows = list(columns(w, a))
        if not any(g and all(g*row[i] <= 0 for row in rows)
                   for i, g in enumerate(goal)):
            raise ValueError("Sign obstruction failed")
        counts.append(len(rows))
    print("Red bases:", len(counts), "column counts:", counts)
    if len(counts) != 20:
        raise ValueError("Incorrect base count")
