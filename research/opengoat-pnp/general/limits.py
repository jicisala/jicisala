"""Check the quartic interpolation bounds and the table in degree-bound.md."""

from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path


def weights(nodes, target):
    return [prod(Q(target - j, i - j) for j in nodes if i != j) for i in nodes]


def check_quartic():
    w = weights((0, 4, 12, 20, 23), 24)
    assert w == [Q(1, 23), -Q(9, 76), Q(5, 22), -Q(3, 4), Q(7680, 4807)]
    assert sum(x for x in w if x > 0) == Q(71, 38) < 2
    a, b = {}, {}
    for m in range(9, 24):
        k = m // 2
        _, v, a[m], u, b[m] = weights((0, 1, 2, k, m - 1), m)
        assert v < 0 and u < 0
        assert a[m] == Q(m*(m-1)*(m-k), 2*(k-2)*(m-3)) > 0
        assert b[m] == Q(m*(m-k), (m-3)*(m-1-k)) > 0
    assert max(a[m] for m in range(10, 24)) == Q(253, 15) < 17
    assert max(b[m] for m in range(10, 24)) == Q(25, 14)
    assert 1 + 3*17 + 255*Q(25, 14) == Q(7103, 14) < 512
    assert 1 + 3*17 + 511*Q(25, 14) < 1024
    assert weights((0, 1, 2, 4, 8), 9)[1] == -15
    bound = 1 + 3*a[9] + 255*b[9]
    assert (a[9], b[9], bound) == (15, Q(15, 8), Q(4193, 8))
    assert bound - Q(128, 9)*b[9] < 512 and bound - 15*Q(8, 9) < 512
    assert 64*9**2 // 10 == 518
    print("Quartic interpolation verified.")


def check_table():
    text = Path(__file__).with_name("degree-bound.md").read_text(encoding="utf-8")
    rows = [list(map(int, line.strip("|").replace(",", "").split("|")))
            for line in text.splitlines() if line.startswith("| ") and line[2].isdigit()]
    assert [r[0] for r in rows] == list(range(1, 6))
    for a, expected_u, expected_h, expected_n in rows:
        length = 2*a*a
        u = 1 + sum(comb(length, j)*comb(length-j-1, a-j)*(2**j-1)
                    for j in range(a % 2, a+1, 2))
        h = u.bit_length() - 1
        n = 2**a * a * h**2 // (h+1)
        assert (u, h, n) == (expected_u, expected_h, expected_n)
    print("All five degree-bound rows verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization so assertions are enabled.")
    check_quartic()
    check_table()
