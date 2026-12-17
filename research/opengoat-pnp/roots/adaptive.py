# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Exact checks for adaptive.md. Python 3.10+, standard library only."""


def check(test):
    if not test:
        raise ArithmeticError("parameter check failed")


def level(delta, q, bits):
    # bits = bit_length((2*b)**(q+1)), thus the strict bound is exact.
    j = t = 1
    while t <= delta + q:
        t *= 3
    while 2 * 3 ** (2 ** (j - 1) + j) < bits:
        j += 1
    return j * (t + q) + delta + 3 * q + 2


def profile(a, b):
    d = [0] * (a + 1)
    base = 2 * b
    power = base
    first = old = level(b - a, 0, power.bit_length())
    q = 0
    while True:
        q += 1
        power *= base
        lq = level(b - a, q, power.bit_length())
        check(lq >= old + 3)
        if lq > a // 2:
            break
        d[lq] = q
        old = lq
    for i in range(1, a // 2 + 1):
        d[i] = d[a - i] = max(d[i], d[i-1])
    check(all(abs(d[i] - d[i-1]) <= 1 for i in range(1, a + 1)))
    check(all(d[i] == d[a-i] and i+d[i] < a for i in range(a)))
    return first, d


def fractions(a, b, low):
    first, d = profile(a, b)
    # pref[j] counts all blue masks of size strictly below j.
    pref = [0]
    c = 1
    for j in range(a+1):
        pref.append(pref[-1]+c)
        c = c * (b-j) // (j+1)
    red = 1
    tested_a = tested_b = 0
    for i in range(a+1):
        bound = a - i - d[i]
        tested_a += red * pref[a-i if i <= low else bound]
        tested_b += red * pref[a-i+1 if i < first else bound]
        red = red * (a-i) // (i+1)
    total = 1 << (a+b)
    print(a, b, first, max(d), tested_a / total, tested_b / total)
    return tested_a, tested_b, total


if __name__ == "__main__":
    for delta, h in ((5,29), (7,31), (12,72), (25,90)):
        check(level(delta, 0, 82) <= h+1)
    for a in range(5,18):
        for b in range(a,20):
            first, d = profile(a,b)
            def width(u):
                return level(b-a,u,((2*b)**(u+1)).bit_length())
            for i in range(a+1):
                q = d[i]
                check((not q or width(q) <= min(i,a-i)) and
                      width(q+1) > min(i,a-i))
    print("a b L(0) maximum-width fraction-A fraction-B")
    for a,b,r,x,p in ((1000,1000,100,4,2),
                      (5000,5000,100,615,9),
                      (5000,5025,228,217,8),
                      (20000,20000,100,16,14)):
        u,v,n = fractions(a,b,r)
        check(max(u,v)*10**p < x*n)
