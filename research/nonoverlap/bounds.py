"""Majorize every arithmetic operation in verify.cpp using Python integers."""

def bound(n, m):
    # Every available word of length i>=2 starts in 0 and ends in 1.
    g = [0, 1] + [2**(i-2) for i in range(2, m+1)]
    a = [0]*(n+1)
    for i in range(1, m+1):
        for j in range(1, m+1):
            if i+j > m:
                a[i+j] += g[i]*g[j]
    w = [1]
    b = [0]
    for t in range(1, n-m):
        b.append(sum(a[j]*w[t-j] for j in range(1, t+1)))
        linear = sum(g[j]*w[t-j] for j in range(1, min(t,m)+1))
        cross = sum(b[j]*w[t-j] for j in range(1, t+1))
        w.append(linear+cross)
    total = sum(a[n-i]*wi for i,wi in enumerate(w))
    return max(a + b + w + [total]) + 1  # include rounding

if __name__ == "__main__":
    limit = max((bound(n,m), n, m) for n in range(35,41) for m in range(2,n//2+1))
    print("Bound including rounding, n, m:", limit)
    if limit[0] >= 2**64:
        raise OverflowError(limit)
    print("All polynomial coefficients and intermediate sums fit in uint64_t.")
