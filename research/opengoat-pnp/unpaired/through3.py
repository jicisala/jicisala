"""Local quartet tests for quintic modular tables. See through3.md.
Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
"""
from itertools import combinations_with_replacement as multisets
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError("quartet-pattern check failed")


def values(i, x):
    """P and Q discrepancies at a four-set with i reds and exponent x."""
    bad = (x-i) % 2
    r = 4-i if bad else i
    y = (x+5-2*r) % 6
    e = 2**x + 2**y - 2**i - 2**(5-i)
    d = 2**(4-x) + 2**(6-y) - 2**(4-i) - 2**(1+i)
    return e, d, bad


def rows(i, n):
    for w in multisets(range(5), n):
        e = d = bad = 0
        for x in w:
            a, b, c = values(i, x)
            e += a
            d += b
            bad += c
        yield ''.join(map(str, w)), e, d, bad


def up(p, i):
    ans = set()
    for u, e, d, a in rows(i+1, p-i):
        for v, f, g, b in rows(i, 7-p+i):
            if ((e+f-(15-3*p)*(i == 3)) % 63 == 0 and
                    (d+g-(3*p-15)*(i == 0)) % 7 == 0 and (b-a) % 3 == 0):
                ans.add((u, v))
    return ans


def down(i):
    ans = set()
    base = 2**i + 2**(5-i)
    for u, e, d, a in rows(i-1, i):
        for v, f, g, b in rows(i, 5-i):
            for x in range(6):
                r = i-a+b if (x-i) % 2 == 0 else 5-i+a-b
                y = (x+5-2*r) % 6
                if ((base+e+f-2**x-2**y) % 63 == 0 and
                        (base+d+g-2**(5-x)-2**(5-y)) % 7 == 0):
                    ans.add((u, v))
    return ans


def swap(patterns):
    def rev(w):
        return ''.join(str(4-int(x)) for x in reversed(w))
    return {(rev(v), rev(u)) for u, v in patterns}


def main():
    for p in (2, 5):
        for i in range(min(p, 3)+1):
            check(swap(up(p, i)) == up(10-p, 3-i))
        print('up', p, [len(up(p, i)) for i in range(min(p, 3)+1)])
    for i in range(3):
        check(swap(down(i)) == down(5-i))
    print('down', [len(down(i)) for i in range(6)])

    # Two red singletons.
    check(up(2, 1) == {('0', '000222'), ('0', '001123'), ('0', '011124'),
                       ('2', '111111'), ('4', '111222')})
    check({v for _, v in up(2, 2) if set(v) <= set('024')} ==
          {'0000000', '2222222', '4444444'})
    check(not any(v == '000' for u, v in down(2)))
    check({u for u, v in down(2) if v == '444'} == {'22'})
    check({v for u, v in up(2, 0) if u == '11'} == {'22333'})
    check({u for u, v in down(1) if v == '1111'} == {'0'})

    # Five red singletons.
    check(up(5, 0) == {('00111', '11'), ('01111', '01'), ('11111', '00'),
                       ('33333', '44'), ('33334', '34'), ('33344', '33')})
    check({v for _, v in down(0) if set(v) <= set('01') or set(v) <= set('34')}
          == {'00000', '01111'})
    check({(u, v) for u, v in down(1) if u in '01' and set(v) <= set('01')}
          == {('0', '1111'), ('1', '0111')})
    check({u for u, v in up(5, 1) if v == '111'} == {'2222'})

    # Interpolating the symmetric sum past five red bits.
    check(sum(comb(6, i)*c for i, c in enumerate((33, -15, 9, -3, 3))) == 63)
    print('All local pattern checks passed.')


if __name__ == '__main__':
    main()
