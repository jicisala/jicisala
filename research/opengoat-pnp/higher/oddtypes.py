"""Check the odd-cap tables in powers.md and the six values in central.md."""
from itertools import combinations_with_replacement

expected = {
    5: {5: [5]},
    7: {1: [0, 1], 7: [6, 7]},
    9: {p: [p] for p in (3, 6, 9)},
    11: {5: [5], 11: [10, 11]},
    13: {1: [0, 1], 7: [6, 7], 13: [8, 11, 12, 13]},
    15: {3: [3], 6: [6], 9: [6, 7, 8, 9], 12: [6, 7, 8, 9, 12],
         15: [6, 7, 8, 9, 12, 15]},
    17: {5: [5], 11: list(range(5, 12)), 17: [5, 6, 7, 8, 9, 10, 13, 16, 17]},
    19: {1: [0, 1], 7: [5, 6, 7], 13: list(range(5, 14)),
         19: list(range(5, 15)) + [17, 18, 19]},
}


def survivors(a, p):
    c = [2 ** (a - j) - 2 ** j for j in range(p + 1)]
    possible = {p}
    for i in reversed(range(p)):
        r = i + 1
        if any((u * c[i] + (v - w) * c[r]) % 63 == 0
               for u in range(1, r + 1)
               for v in range(a + 2 - r if r in possible else 1)
               for w in (0, 1)):
            possible.add(i)
    return sorted(possible)


for a, check in expected.items():
    got = {p: survivors(a, p) for p in range(1, a + 1)
           if (p - a) % 3 == 0 and (2**p + 2**(a-p) - 1 - 2**a) % 63 == 0}
    if got != check:
        raise ValueError(got)
    print(a, got)

values = {x for row in combinations_with_replacement([2**k for k in range(7)], 5)
          if sum(row) == 80 for x in row}
if values != {2, 4, 8, 16, 32, 64} or len({v % 63 for v in values}) != 6:
    raise ValueError(values)
print("central values", sorted(values))

def pairs(r, a=15):
    def c(j):
        return 2**(a-j) - 2**j
    return {(u, v) for u in range(r + 1) for v in range(a+2-r)
            if any((u*c(r-1) + (v-w)*c(r)) % 63 == 0 for w in (0, 1))}


if (pairs(9) != {(0, 0), (0, 1), (7, 7)} or {u for u, v in pairs(10)} != {0, 9}
        or any(u and not v for r in (7, 8) for u, v in pairs(r))):
    raise ValueError("cap 15 incidence test")
print("cap 15 incidence tests verified")
if {u for u, v in pairs(8, 17)} != {0, 7}:
    raise ValueError("cap 17 incidence test")
print("cap 17 incidence test verified")
for i, counts in ((5, {5}), (8, {7, 9})):
    if {u for u, v in pairs(i+1, 19) if u} != counts:
        raise ValueError("cap 19 incidence test")
print("cap 19 incidence tests verified")
