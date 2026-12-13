// Eight blues, no active triples with fewer than two reds. C++20.
// The included file also enumerates weighted cubic restrictions.
#define QUINTIC_LIBRARY
#include "quintic.cpp"

namespace marked {
int mod(int x) { return (x % 7 + 7) % 7; }
constexpr int U[] = {1,2,4};
constexpr int V[] = {1,2,3,4,5,6};
int decode(int e) {
    constexpr int f[] = {0,1,2,1,4,4,2};
    return f[e];
}
bool positive(int x) { return x == 1 || x == 2 || x == 4; }
bool negative(int x) { return x == 3 || x == 5 || x == 6; }
void check(bool ok) {
    if (!ok) throw runtime_error("surviving marked pair");
}

namespace one {
constexpr int all = 127;
int D[128], K[128];
Row order, done[128];
long long patterns, completions;

// Could a polynomial of degree <=3 agree with the required F values?
bool consistent() {
    int a[128][65]{}, m = 0;
    for (int y = 0; y <= all; ++y) {
        int v = mod(D[y] + K[y]);
        if (!v) continue;
        int j = 0;
        for (int t = 0; t <= all; ++t) if (size_of(t) <= 3)
            a[m][j++] = (t & y) == t;
        a[m++][64] = mod(negative(v) ? -v : 4*v);
    }
    int pivot = 0;
    for (int j = 0; j < 64; ++j) {
        int k = pivot;
        while (k < m && !a[k][j]) ++k;
        if (k == m) continue;
        swap(a[k], a[pivot]);
        int d = a[pivot][j];
        for (int i = pivot+1; i < m; ++i) if (a[i][j]) {
            int w = a[i][j];
            for (int l = j; l <= 64; ++l)
                a[i][l] = mod(d*a[i][l] - w*a[pivot][l]);
        }
        ++pivot;
    }
    for (int i = pivot; i < m; ++i) if (a[i][64]) return false;
    return true;
}

void assign(int j) {
    if (j == int(order.size())) {
        ++completions;
        check(!consistent());
        return;
    }
    int t = order[j];
    for (int v : {0,1,2,4}) {
        if (!v && size_of(t) == 1) continue;
        K[t] = v;
        bool ok = true;
        for (int y : done[t]) {
            int s = size_of(y);
            int value = -(s-1)*(s-2)/2;
            for (int i = 1; i <= y; i *= 2) if (i & y) value -= (s-2)*K[i];
            for (int p : pairs[y]) value += K[p];
            K[y] = mod(value);
            if (negative(mod(K[y]+D[y])) != (s % 3 == 0)) {
                ok = false;
                break;
            }
        }
        if (ok) assign(j+1);
    }
}

void verify() {
    auto rows = weighted_triples(7);
    rows.insert(Row(triples[all].size(), 0));
    K[0] = 6;
    for (int y = 1; y <= all; ++y) {
        if (size_of(y) <= 2) order.push_back(y);
        else done[pairs[y].back()].push_back(y);
    }
    for (const auto& row : rows) for (int scalar : U) {
        int j = 0;
        for (int t : triples[all]) label[t] = scalar*row[j++] % 7;
        for (int y = 0; y <= all; ++y) {
            int v = 0;
            for (int t : triples[y]) v += label[t];
            D[y] = v % 7;
        }
        if (D[all]) continue;
        ++patterns;
        assign(0);
    }
    cout << "one mark, base rows and quadratic extensions "
         << patterns << ' ' << completions << '\n';
}
} // namespace one

// A row is indexed by subsets of the marked coordinates.
template<int k> using Table = array<int, (1<<k)>;
template<int k> struct RowData {
    Table<k> e{}, f{};
    bool roots() {
        for (int i = 0; i < (1<<k); ++i) {
            if (!e[i]) return false;
            f[i] = decode(e[i]);
        }
        return true;
    }
    int coeff(int mask) const {
        int value = 0;
        for (int s = mask;; s = (s-1)&mask) {
            value += (size_of(s^mask) % 2 ? -1 : 1) * f[s];
            if (!s) break;
        }
        return mod(value);
    }
};

namespace three {
using Data = RowData<3>;
Data base;
vector<Data> choices;
Row allowed, lookup[7][2401];
int sing[4], pair_index[4][4];
long long counts[4];

int d(const Data& s) { return mod(s.e[3]-s.e[1]-s.e[2]+s.e[0]); }
int key(const Data& a, const Data& b, const Data& c) {
    int x = 0;
    for (int p : {3,5,6,7})
        x = 7*x + mod(a.coeff(p) + b.coeff(p) - c.coeff(p));
    return x;
}

void prepare(int t) {
    choices.clear();
    for (auto& a : lookup) for (auto& b : a) b.clear();
    for (int h = 0; h < 7; ++h) for (int a : U)
    for (int i : V) for (int j : V) for (int k : V) {
        Data s;
        s.e = {a,i,j,mod(h+i+j-a),k,mod(h+i+k-a),mod(h+j+k-a),
               mod(t-1+3*h+i+j+k-2*a)};
        if (!s.roots()) continue;
        lookup[h][key(s,s,s)].push_back(int(choices.size()));
        choices.push_back(s);
    }
}

const Data& singleton(int i) { return choices[sing[i]]; }

// Interpolate the rows with three or four unmarked bits selected.
bool compatible(int n) {
    Data s[16];
    s[0] = base;
    for (int i = 0; i < n; ++i) {
        s[1<<i] = singleton(i);
        for (int j = 0; j < i; ++j)
            s[(1<<i)|(1<<j)] = choices[pair_index[i][j]];
    }
    for (int y = 1; y < (1<<n); ++y) {
        int k = size_of(y);
        if (k < 3) continue;
        Data t;
        for (int z = (y-1)&y;; z = (z-1)&y) {
            int w = size_of(y^z)%2 ? 1 : -1;
            for (int p = 0; p < 8; ++p) {
                t.e[p] += w*s[z].e[p];
                t.f[p] += w*s[z].f[p];
            }
            if (!z) break;
        }
        int ce = 0, cf = 0;
        if (k == 3) {
            int u = 1;
            for (int i = 0; i < n; ++i) if (y>>i&1) u += d(singleton(i))-1;
            ce = mod(u) - t.e[0];
            cf = decode(mod(u)) - t.f[0];
        }
        for (int p = 0; p < 8; ++p) {
            int e = s[y].e[p] = mod(t.e[p]+ce);
            int f = s[y].f[p] = mod(t.f[p]+cf);
            bool zero = k == 3 && p != 0 && p != 7;
            if (!positive(f) || (e == 0) != zero || (e && f != decode(e))) return false;
        }
    }
    return true;
}

void search(int i, int j) {
    if (j == i) {
        ++counts[i];
        if (i >= 2 && !compatible(i+1)) return;
        check(i < 3);
        for (int s : allowed) if (s >= sing[i]) {
            sing[i+1] = s;
            search(i+1,0);
        }
        return;
    }
    const Data &a = singleton(i), &b = singleton(j);
    for (int s : lookup[mod(d(a)+d(b)-1)][key(a,b,base)]) {
        pair_index[i][j] = s;
        search(i,j+1);
    }
}

void verify() {
    for (int t : V) {
        prepare(t);
        base.e[0] = 1;
        base.e[7] = t;
        for (int scalar : {1,2})
        for (int i : {1,2}) for (int j : {1,2}) for (int k : {1,2})
        for (int a : U) for (int b : U) for (int c : U) {
            base.f = {1,scalar*i,scalar*j,a,scalar*k,b,c,decode(t)};
            allowed.clear();
            for (int id = 0; id < int(choices.size()); ++id) {
                const auto& e = choices[id].e;
                if (e[0] != 1 && e[0] != (scalar == 1 ? 4 : 2)) continue;
                if (negative(e[1]) && negative(e[2]) && negative(e[4]) &&
                    base.coeff(7) == choices[id].coeff(7)) allowed.push_back(id);
            }
            for (int s : allowed) {
                sing[0] = s;
                search(0,0);
            }
        }
    }
    cout << "three marks, partial lists";
    for (long long x : counts) cout << ' ' << x;
    cout << '\n';
}
} // namespace three

namespace four {
using Data = RowData<4>;
long long profiles, joins;

void solve(const Table<4>& e) {
    ++profiles;
    vector<Data> one_bit, two_bits;
    for (int a : U)
    for (int i : V) for (int j : V) for (int k : V) for (int l : V) {
        int values[] = {i,j,k,l};
        Data t;
        for (int p = 0; p < 16; ++p) {
            int v = e[p] + a-1;
            for (int h = 0; h < 4; ++h) if (p>>h&1) v += values[h]-a+1;
            t.e[p] = mod(v);
        }
        if (!t.roots() || t.coeff(15)) continue;
        two_bits.push_back(t);
        if (negative(i) && negative(j) && negative(k) && negative(l)) one_bit.push_back(t);
    }
    for (int i = 0; i < int(one_bit.size()); ++i)
    for (int j = i; j < int(one_bit.size()); ++j)
    for (const Data& c : two_bits) {
        const Data &a = one_bit[i], &b = one_bit[j];
        bool ok = true;
        for (int v = 0; v < 4; ++v) {
            int t = 15^(1<<v);
            if (a.coeff(t) != b.coeff(t) || a.coeff(t) != c.coeff(t)) ok = false;
        }
        if (!ok) continue;
        ++joins;
        Table<4> q;
        for (int p = 0; p < 16; ++p) q[p] = a.f[p]+b.f[p]-c.f[p];
        int intercept = 1-q[0], h[4], sum = 0;
        for (int i = 0; i < 4; ++i) {
            int t = 15^(1<<i);
            h[i] = decode(e[t])-q[t]-intercept;
            sum += h[i];
        }
        bool has1 = false, has4 = false;
        for (int p = 0; p < 16; ++p) {
            int v = q[p]+intercept;
            for (int i = 0; i < 4; ++i) if (p>>i&1) v += 5*sum-h[i];
            v = mod(v);
            if (!positive(v)) ok = false;
            if (size_of(p) == 1) {
                has1 |= v == 1;
                has4 |= v == 4;
            }
        }
        check(!ok || (has1 && has4));
    }
}

void verify() {
    for (int a : V) for (int b : V) for (int c : V) for (int d : V) {
        if (a>b || b>c || c>d || mod(a+b+c+d) != 1) continue;
        Table<4> e{};
        e[0] = 1;
        e[14] = a; e[13] = b; e[11] = c; e[7] = d;
        solve(e);
    }
    cout << "four marks, base profiles and joins " << profiles << ' ' << joins << '\n';
}
} // namespace four
} // namespace marked

int main() {
    marked::one::verify();
    marked::three::verify();
    marked::four::verify();
}
