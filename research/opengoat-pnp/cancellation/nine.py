"""Additional label for the case of negative mass nine."""
from itertools import product
from ten import Z, chi, kernel


def check(origin):
    f = [-1 if (z ^ origin) in (0, 1, 2, 4, 8) else 1 for z in Z]
    q = [sum(f[z]*chi(d, z) for z in Z)//2 for d in Z]
    missing = [d for d in Z if abs(q[d]) == 3]
    if len(missing) != 6:
        raise ValueError("Unexpected spectrum")
    counts = [0]*5
    for signs in product((-1, 1), repeat=6):
        counts[0] += 1
        g = [sum(s*chi(d, z) for s, d in zip(signs, missing)) % 3 for z in Z]
        if not g[0]:
            continue
        counts[1] += 1
        labels = [z + 16*(g[z] != g[0]) for z in Z if z and g[z]]
        table = [f[v % 16]*(g[v % 16] - (-1)**(v//16)*g[0]) for v in range(32)]
        checked = set()

        def extend(L, S, v, a):
            # L and S list the labels and t signs of all existing subsets.
            # The new coordinate has packed label v and character sign a.
            length = len(L)
            labels2 = L + [x ^ v for x in L]
            sign2 = S + [a*t*f[x % 16]*f[(x ^ v) % 16] for x, t in zip(L, S)]
            for mask in range(length, 2*length):
                j = mask
                r = size = 0
                while j:
                    r += sign2[mask] != sign2[mask ^ (j & -j)]
                    size += 1
                    j &= j - 1
                residue = (4*(r + table[labels2[mask]]) + 3*(sign2[mask] < 0)) % 6
                if residue > size:
                    return None
            return labels2, sign2

        def search(B, L, S):
            if len(B) < 5:
                for v in labels:
                    if B and v % 16 <= B[-1][0] % 16:
                        continue
                    if v in L:
                        continue
                    for a in (-1, 1):
                        trial = extend(L, S, v, a)
                        if trial:
                            search(B + [(v, a)], *trial)
                return
            counts[2] += 1
            possible = frozenset(v % 16 for v in labels
                                 if any(extend(L, S, v, a) for a in (-1, 1))
                                 or any(v == w for w, _ in B))
            if possible not in checked:
                rows = [[chi(d, z) for d in missing] for z in Z if z and z not in possible]
                # The extra frequency has weight a.
                rows.append([8*(d == 0) - sum(chi(d, v % 16) for v in labels if v >= 16)
                             for d in missing])
                if kernel(rows, 6) is not None:
                    raise ValueError("Possible nonzero imbalance")
                checked.add(possible)
            counts[3] += 1
            if all(extend(L, S, v, -a) for v, a in B):
                raise ValueError("Possible paired basis")
            counts[4] += 1

        search([], [0], [1])
    return counts


if __name__ == "__main__":
    print("origin cases at_zero bases rank6 rejected")
    for origin in (7, 15):
        print(origin, *check(origin))
