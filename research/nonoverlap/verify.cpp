// Exact upper and lower bounds for binary non-overlapping codes.
// C++17. No data files, random choices, floating point, or unchecked pruning.
// Published by 宋尚儒. Proof and implementation by OpenAI Codex (AI).
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {
using Z = std::uint64_t;
using Poly = std::array<Z, 41>;
using std::min;
using std::max;

void require(bool ok) {
    if (!ok) throw std::runtime_error("verification failed");
}

// Numerical safety is established independently by bounds.py. This
// additional checked build can be selected with -DCHECK_ARITHMETIC.
inline void add_product(Z &s, Z x, Z y) {
#ifdef CHECK_ARITHMETIC
    if (x) require(y <= (~Z(0) - s) / x);
#endif
    s += x * y;
}
inline Z plus(Z a, Z b) {
#ifdef CHECK_ARITHMETIC
    require(a <= ~Z(0) - b);
#endif
    return a + b;
}

// The left side contains a singleton at 1,2,3,4,h and is empty elsewhere.
Z construction(int n, int h) {
    Poly r{};
    r[1] = 1;
    for (int k = 2; k <= n; ++k) {
        Z size = 0;
        for (int j : {1,2,3,4,h}) if (j < k) size = plus(size,r[k-j]);
        Z left = (k <= 4 || k == h) ? 1 : 0;
        require(size >= left);
        r[k] = size - left;
    }
    return r[n];
}

struct Proof {
    int n;
    Z target;
    Poly l{0,1,1}, r{0,1,0};
    Poly tested{}, split{}, advanced{};

    // A is the part of l*r strictly above degree m.
    // Construct W and B=A*W in increasing degree, only as far as needed.
    Z bound(int m, const Poly &a, int mode) const {
        Poly w{1}, b{};
        for (int t = 1; t <= n-m-1; ++t) {
            Z x = 0, y = 0, z = 0;
            for (int j = 1; j <= min(t,m); ++j) {
                add_product(x,l[j],w[t-j]);
                add_product(y,r[j],w[t-j]);
            }
            for (int j = m+1; j <= min(t,2*m); ++j)
                add_product(b[t],a[j],w[t-j]);
            for (int j = m+1; j <= t; ++j)
                add_product(z,b[j],w[t-j]);
            if (mode == 0) w[t] = max(x,plus(y,z));
            if (mode == 1) w[t] = max(plus(x,z),y);
            if (mode == 2) w[t] = plus(max(x,y),plus(z,1)/2);
        }
        Z total = 0;
        for (int i = m+1; i <= min(n,2*m); ++i)
            add_product(total,a[i],w[n-i]);
        return total;
    }

    // At depth m, all earlier splits are fixed. The current left count
    // ranges over [lo,hi], inclusive, and the total at m is v.
    void visit(int m, Z v, Z lo, Z hi) {
        require(lo <= hi && hi <= v);
        ++tested[m];
        l[m] = hi;
        r[m] = v - lo;
        Poly a{};
        for (int i = 1; i <= m; ++i)
            for (int j = m+1-i; j <= m; ++j)
                add_product(a[i+j],l[i],r[j]);

        for (int mode = 0; mode < 3; ++mode)
            if (bound(m,a,mode) <= target) return;
        if (lo < hi) {
            ++split[m];
            Z mid = lo + (hi-lo)/2;
            visit(m,v,lo,mid);
            visit(m,v,mid+1,hi);
        } else {
            // Fail closed. No midpoint leaf is accepted on faith.
            require(m < n/2);
            ++advanced[m];
            visit(m+1,a[m+1],0,a[m+1]);
        }
    }
    void run() {
        visit(2,1,1,1);
        Z count = 0;
        for (int m = 2; m <= n/2; ++m) {
            if (!tested[m]) break;
            require(tested[m] == (m==2 ? 1 : advanced[m-1]) + 2*split[m]);
            std::cout << "m=" << m << " tested=" << tested[m]
                      << " bisected=" << split[m] << " advanced=" << advanced[m] << '\n';
            count += tested[m];
        }
        std::cout << "S(" << n << ") = " << target << " verified, "
                  << count << " interval nodes\n" << std::flush;
    }
};
} // namespace

int main(int argc, char **argv) {
    try {
        int low = argc > 1 ? std::stoi(argv[1]) : 35;
        int high = argc > 2 ? std::stoi(argv[2]) : low;
        require(35 <= low && low <= high && high <= 40);
        for (int n = low; n <= high; ++n) {
            int h = n <= 37 ? 7 : 6;
            Proof proof{n, construction(n,h)};
            proof.run();
        }
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
