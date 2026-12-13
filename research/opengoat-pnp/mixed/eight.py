"""Integer arithmetic for the nine-element corner argument in eight.md."""
from math import comb


def check(statement):
    if not statement:
        raise ValueError("Arithmetic mismatch")


rows = [
    (9, (0, 1, 2, 8, 9), 7, (15, -5, 1, 5, -15)),
    (9, (0, 1, 2, 8, 9), 3, (35, -15, 5, 1, -5)),
    (9, (0, 1, 2, 8, 9), 4, (105, -40, 10, 5, -24)),
    (8, (0, 1, 2, 7, 8), 3, (20, -10, 4, 1, -4)),
    (8, (0, 1, 2, 7, 8), 4, (45, -20, 6, 4, -15)),
    (7, (0, 1, 5, 6, 7), 2, (-6, 3, 1, -3, 6)),
]


def recover(index, sums):
    return sum(w * z for w, z in zip(rows[index][3], sums, strict=True))


for index, (m, ranks, target, weights) in enumerate(rows):
    for d in range(5):
        def layer(k):
            return comb(m-d, k-d) if k >= d else 0
        check(recover(index, map(layer, ranks)) == layer(target))

# An affine identity holds if it holds at zero and at every unit vector.
for i in range(-1, 8):
    p, q, p_i, q_i, M_i, q_e, K_e, U = (int(j == i) for j in range(8))
    whole = (0, p, q, 9*255, 511)
    A = 36*127 - recover(0, whole)
    check(A == 762 + 5*p - q)
    check(recover(1, whole) == -260 - 15*p + 5*q)
    check(recover(2, whole) == -789 - 40*p + 10*q)
    deleted = (0, p-p_i, q-q_i, 8*127-M_i, 255)
    check(recover(3, deleted) == -4 - 10*(p-p_i) + 4*(q-q_i) - M_i)
    check(recover(4, deleted) == 239 - 20*(p-p_i) + 6*(q-q_i) - 4*M_i)
    # U denotes M_i + M_j - a_e in the pair row.
    pair = (q_e, K_e, 21*127-A+U, 7*255, 511)
    check(recover(5, pair) == 378 - A + U + 3*K_e - 6*q_e)

for b in range(5):
    check(comb(b, 2) == b - 1 + (b in (0, 3)) + 3*(b == 4))

for j in range(-1, 10):
    p, q, P, Q, R, M, I, K0, Z4, zL = (int(k == j) for k in range(10))
    A = 762 + 5*p - q
    K, Z = -260 - 15*p + 5*q, -789 - 40*p + 10*q
    incK = 5*K - (-20 - 10*(5*p-P) + 4*(5*q-Q) - M)
    incZ = 5*Z - (1195 - 20*(5*p-P) + 6*(5*q-Q) - 4*M)
    K3 = Z4 + R - P - zL
    pairsK = incK - K + K0 + K3
    pairsZ = 10*(378-A) + 4*M - I + 3*pairsK - 6*R
    left = pairsZ - incZ + Z - 3*Z4 + 3*zL
    check(left == 3*M-I-2549-20*p-13*P+6*Q-3*R+3*K0)

check(2549 - 3*4*7 - (9*10+6*20)*3 == 1835)
check(762-108 == 654 and (239+6*84)//4 == 185)
check(654-541 == 113 and 378-654+127+3*49 < 0)
costs = [128 - 2**j for j in range(7)]
check([x for x in costs if x >= 113 and x+64 <= 185] == [120])
check(8*64+120 < 654 <= 128+541 < 9*64+3*32)
check(3*5*128-3*64 < 1835)
check([(p, q) for p in range(9) for q in range(85) if q != 83
       and 239-20*p+6*q >= 4*184] == [(0, 84)])
check(762-105 == 657 < 576+48*2)
check(654-2*120-6*64 == 30 and 657-2*120-6*64 == 33)
check(sorted(x-64 for x in costs if x > 64)[:2] == [32, 48])
check(3*(2*120+3*128)-64 < 1835)
print("Checked six interpolation rows, the affine identities and both graph cases.")
