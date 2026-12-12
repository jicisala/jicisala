"""Exact certificates and finite checks for A137644 and A137637.

Python 3.9+ with SymPy (tested with 1.14.0). No network access.
Entries of a vector are p_j(n), ordered from lag zero upwards.
"""
from math import comb
import sympy as s

n, x, t, z = s.symbols("n x t z")

# The two conjectured recurrences of R. J. Mathar (11 Dec 2026).
A4 = [
    45*n*(n-1),
    -2*(157*n-66)*(n-1),
    12*(-3*n**2+21*n-26),
    -2*(14*n+3)*(n-2),
    -4*(2*n-5)*(n-3),
]
B5 = [
    -(n+2)*(73*n-24),
    2*(70*n**2+184*n+211),
    1113*n**2+126*n+604,
    4*(456*n**2-525*n+122),
    4*(310*n**2-696*n+291),
    2*(79*n-63)*(2*n-5),
]
# Shorter formulas already in Georg Fischer's jOEIS implementations (see README).
A3 = [
    -5*n*(n-1)*(70*n-113),
    24*(n-1)*(105*n**2-222*n+86),
    -4*(n-1)*(70*n**2-183*n+122),
    2*(n-2)*(2*n-3)*(70*n-43),
]
B4 = [
    -(n+2)*(n**3-6*n**2+15*n-6),
    3*n**4-15*n**3+29*n**2+23*n+32,
    2*(6*n**4-27*n**3+43*n**2+46*n+2),
    2*(6*n**4-27*n**3+51*n**2+n-23),
    2*(2*n-3)*(n**3-3*n**2+6*n+4),
]


def check_same(a, b):
    if a != b:
        raise ArithmeticError((a, b))


def euler_coefficients(p):
    """W_i(x) in L = sum_i W_i(x) theta^i, all x's on the left."""
    poly = sum(x**j * q.subs(n, z+j) for j, q in enumerate(p))
    return s.Poly(poly, z).all_coeffs()[::-1]


def apply(p, argument, f, step):
    result = 0
    for i, wi in enumerate(euler_coefficients(p)):
        if i:
            f = s.cancel(step(f))
        result += wi.subs(x, argument) * f
    return s.cancel(result)


def certificates():
    h = t*(1-t-t**2)/(1+t)
    Q = 1-2*t*(1+t)**2
    R = 4*x**3-4*x**2+36*x-5
    D = 1-4*x*(1+x)**2
    check_same(s.cancel(h.diff(t)-Q/(1+t)**2), 0)
    check_same(s.resultant(Q, s.cancel((1+t)*(h-x)), t), R)
    check_same([s.discriminant(p, v) for p, v in ((Q,t),(R,x),(D,x))],
               [-140, -686000, -688])
    for p in (A4, A3):
        rem = apply(p, h, (1+t)/Q, lambda f: h*f.diff(t)/h.diff(t))
        check_same(rem, 0)
        print(f"A{len(p)-1}: exact residual {rem}")
    H = 1/(2*x**2*(1+x)**2)
    for p, expected in [(B5, 48+48*x), (B4, 12)]:
        u = apply(p, x, -H, lambda f: x*f.diff(x))
        v = apply(p, x, H*(1-2*x*(1+x)**2),
                  lambda f: x*(f.diff(x)-f*D.diff(x)/(2*D)))
        check_same((u, v), (expected, 0))
        print(f"B{len(p)-1}: rational residual {u}, radical numerator {v}")


def row(r, m):
    return sum(comb(2*k+r, k)*comb(2*k+r, m-k) for k in range(m+1))


def diagonal(m):
    return sum(comb(m+k, k)*comb(m+k, m-k) for k in range(m+1))


def check_terms(seq, p, residual):
    coeff = [s.lambdify(n, q, modules="math") for q in p]
    for m in range(len(seq)):
        val = sum(q(m)*seq[m-j] for j, q in enumerate(coeff) if j <= m)
        check_same(val, residual.get(m, 0))


def degree_test(seq, width, deg, start, expected):
    size = (width+1)*(deg+1)
    matrix = s.Matrix([
        [m**i * (seq[m-j] if m >= j else 0)
         for j in range(width+1) for i in range(deg+1)]
        for m in range(start, start+size)])
    det = int(matrix.det(method="domain-ge")) % 10007
    check_same(det, expected)
    print(f"width {width}, degree <= {deg}: {size}x{size} determinant mod 10007 = {det}")


def construct_row(r):
    """Produce a recurrence of width 4 for any positive fixed row of A137634.

    Find a null vector by exact linear algebra on polynomials, without using
    any terms of the sequence. Return p_j(n) for j=0,...,4, up to scale.
    """
    if not isinstance(r, int) or r < 1:
        raise ValueError("Expected a positive integer row index")
    D = 1-4*x*(1+x)**2
    T = (1+x)*D
    d = 3*(r//2)+1
    N = sum(comb(r, 2*i)*D**i for i in range(r//2+1))
    cols = []
    for i in range(d+1):
        common = s.Poly(N*T**(d-i), x)
        cols.extend(common*s.Poly(x**j, x) for j in range(5))
        if i < d:
            multiplier = r*T + r*x*D + i*x*T.diff(x) + x*(1+x)*D.diff(x)/2
            N = s.expand(x*T*N.diff(x)-multiplier*N)
    M = s.Matrix([[p.nth(i) for p in cols] for i in range(max(p.degree() for p in cols)+1)])
    vec = M.nullspace()[0]
    check_same(M*vec, s.zeros(M.rows, 1))
    scale = s.ilcm(*(q.q for q in vec))
    return [s.factor(sum(scale*vec[5*i+j]*(n-j)**i for i in range(d+1)))
            for j in range(5)]


if __name__ == "__main__":
    certificates()
    A = [diagonal(m) for m in range(201)]
    B = [row(2, m) for m in range(201)]
    check_same(A[:6], [1, 3, 16, 95, 591, 3780])
    check_same(B[:6], [1, 6, 32, 170, 899, 4764])
    for p in (A4, A3):
        check_terms(A, p, {})
    check_terms(B, B5, {0: 48, 1: 48})
    check_terms(B, B4, {0: 12})
    print("Both binomial sums checked at n=0,...,200 for all four identities")
    degree_test(A, 3, 2, 3, 6252)
    degree_test(B, 4, 3, 1, 2702)
    for r in (1, 2, 3, 4):
        v = construct_row(r)
        seq = [row(r, m) for m in range(61)]
        for m in range(4, len(seq)):
            check_same(sum(q.subs(n, m)*seq[m-j] for j, q in enumerate(v)), 0)
        print(f"Constructed row {r}: width 4, degree {max(s.degree(q,n) for q in v)}")
