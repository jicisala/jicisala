# Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""Necessary patterns with six incorrect mixed triple parities. See cross.md."""
from collections import defaultdict
from itertools import combinations, permutations

pairs = list(combinations(range(5), 2))
triples = list(combinations(range(5), 3))


def check(test):
    if not test:
        raise ArithmeticError("unexpected pattern")


def halves():
    # For each pure-color pair, the number of incident mixed errors
    # equals the number of incident pure errors modulo three.
    pure = defaultdict(list)
    for h in range(1024):
        s = tuple(sum(1 for k,t in enumerate(triples)
                      if h>>k&1 and set(e)<=set(t)) % 3 for e in pairs)
        pure[s].append(h)
    check(pure[(0,)*10] == [0,1023])
    for i in range(5):
        s = tuple(int(i not in e) for e in pairs)
        mark = sum(1<<k for k,t in enumerate(triples) if i in t)
        check(pure[s] == [mark])
    for H in combinations(range(50), 3):
        # Each error has one point of the first color, two of the second.
        degrees = [[0]*5 for _ in range(5)]
        counts = [0]*10
        for e in H:
            k,j = divmod(e,10)
            counts[j] += 1
            for i in pairs[j]:
                degrees[k][i] += 1
        for g in pure[tuple(d%3 for d in counts)]:
            grid = tuple(v%3 for row in degrees for v in row)
            yield grid,H,g


def main():
    lookup = defaultdict(list)
    for q,H,g in halves():
        lookup[q].append((H,g))
    patterns = set()
    for q,rows in lookup.items():
        other = tuple(q[i%5*5+i//5] for i in range(25))
        for H,g in rows:
            for K,t in lookup.get(other,()):
                if (t.bit_count()-g.bit_count())%3 == 0:
                    patterns.add((H,g,K,t))
    def code(r,b):
        return tuple(sorted(10*i + pairs.index(tuple(sorted(j for j in b if j!=v)))
                            for i,v in zip(r,b)))
    target = set()
    for r in triples:
        for b in triples:
            for p in permutations(b):
                target.add((code(r,p),1<<triples.index(b),
                            code(p,r),1<<triples.index(r)))
    check(patterns == target and len(patterns)==600)
    print("One-sided patterns: 50. Three on each side:",len(patterns))


if __name__=="__main__":
    main()
