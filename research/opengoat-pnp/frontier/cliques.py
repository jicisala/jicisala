"""Check the even-q, undoubled case in Section 4 of quintic.md."""
from itertools import combinations


def test(overlap):
    size = 8 - overlap
    left = 15
    right = 15 << (4 - overlap)
    groups = [left, right]
    layers = [[sum(1 << i for i in s) for s in combinations(range(size), k)]
              for k in range(5)]

    def marks(s):
        # The two Boolean indicators B_x and B_z given by clique edge counts.
        return sum((m * (m - 1) // 2) % 3
                   for m in ((s & group).bit_count() for group in groups))

    def possible(bits):
        w = {0: 0}
        w.update({1 << i: (bits >> i) & 1 for i in range(size)})
        for k in (2, 3):
            for s in layers[k]:
                deleted = sum(w[s ^ i] for i in layers[1] if s & i)
                w[s] = (deleted + marks(s)) * pow(k-1, -1, 3) % 3
                if w[s] == 2:
                    return False
        for s in layers[4]:
            if s in groups:
                continue
            # Each clique misses a bit of s, so (7) forces a zero coefficient.
            value = sum((-1)**(3-k) * w[t] for k in range(4)
                        for t in layers[k] if t & s == t) % 9
            if value > 1:
                return False
        return True

    if any(possible(bits) for bits in range(1 << size)):
        raise ValueError(overlap)
    print("overlap", overlap, "singleton patterns excluded", 1 << size)


if __name__ == "__main__":
    for shared in range(4):
        test(shared)
