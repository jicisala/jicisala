"""Arithmetic checks for majority65.md. No dependencies beyond Python 3.10+."""
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError("failed check")


if __name__ == "__main__":
    check([n for n in range(67) if n % 65 <= 1] == [0, 1, 65, 66])
    check([comb(n, 65) % 65 for n in range(65, 72)] == [1]*5 + [14, 14])
    check(67//(67-65) == 33 and 70//(70-65) == 14)
    check([d for d in range(15) if (14-d) % 65 <= 1] == [13, 14])
    check((71*13+5)//6 == 154 and (71*14)//6 == 165)
    check(all((14-d) % 65 > 1 for d in range(154, 166)))
    check(64*65//63 == 66 and 64*(4096-65) > 2*4096)
    check(65+2*16 > 70)
    check(81+(81-9)//2-1 == 116)
    print("No high 71-set. The support bound is 70. Cap 81 covers b through 116.")
