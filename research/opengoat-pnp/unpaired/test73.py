"""73 parity tests at modular caps (5,5). See test73.md.
Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""
from itertools import combinations
from math import prod

LINES = {2: "017 145 046 137 123 136 016 012 127 167",
         5: "245 145 037 017 157 126 457 156 246 237"}


def check(ok):
    if not ok:
        raise ArithmeticError("failed parity check")


def verify(p):
    c = [-1]*p + [1]*(10-p)
    line = [tuple(map(int, t)) for t in LINES[p].split()]
    check(len(set(line)) == len(line) == 10)
    check(set(line) <= set(combinations(range(8), 3)))
    check(c[0]*c[7] == -1 and c[8] == c[9] == 1)

    def sign(T):
        return prod(c[i] for i in T)

    K = sum(sign(T) for T in combinations(range(10), 3))
    check(K == {2: 8, 5: 0}[p])
    passed = []
    for mask in range(1 << 10):
        errors = [T for j, T in enumerate(line) if mask >> j & 1]
        if (K + sum(map(sign, errors))) % 3:
            continue
        if all(sum(sign(T)*c[i] for T in errors if i in T) % 3 != 2
               for i in range(8)):
            passed.append(mask)
    check(passed == ([] if p == 2 else [0]))
    print("red count", p, "survivors", len(passed))


if __name__ == "__main__":
    for p in LINES:
        verify(p)
