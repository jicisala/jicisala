"""Check the ten omitted triples in each two-color pattern in erasure.md."""
from itertools import combinations

# Digits are the vertices. The first two in each word have the same color.
patterns = {
    1: "140 170 250 290 350 360 460 680 690 780",
    2: "018 230 280 290 461 480 571 581 670 790",
    3: "016 023 123 340 360 390 571 591 671 892",
    4: "029 036 129 136 451 460 491 583 681 793",
    5: "035 126 138 245 561 570 592 692 780 894",
}


def omitted(m):
    return [tuple(map(int, word)) for word in patterns[m].split()]


def check(ok):
    if not ok:
        raise ArithmeticError("failed triple check")


def verify(m):
    triples = omitted(m)
    color = [-1 if i < m else 1 for i in range(10)]
    check(len(triples) == len({frozenset(t) for t in triples}) == 10)
    for a,b,c in triples:
        check(len({a,b,c}) == 3 and color[a] == color[b] == -color[c])
    signatures = [[sum(color[i]*color[j] for i,j in combinations(t,2)
                       if v not in (i,j) and v in t) for v in range(10)]
                  for t in triples]
    for mask in range(1,1024):
        chosen = [signatures[i] for i in range(10) if mask >> i & 1]
        check(any(sum(col)%3 == 2 for col in zip(*chosen)))
    print("smaller class",m,"nonempty selections excluded",1023)


if __name__ == "__main__":
    for m in range(1,6):
        verify(m)
