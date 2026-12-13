// Exact p=1 elimination for complementary degree caps (4,6) on ten bits.
// C++17, standard library. Read the four-column cases on standard input.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

namespace {
using std::array;
using std::vector;
using Key = array<int,45>;
constexpr int N = 1 << 10;
constexpr int offset = 21;
// Triple R is in [-21,2], so eight shifted entries sum to at most 184.
using Sums = std::bitset<185>;

void require(bool test) {
    if (!test) throw std::logic_error("Unexpected data or surviving assignment");
}
int weight[N], R[N], label[N], target[N], four_base[N];
int pop[32], low[32];
vector<int> masks[5], pairs_of[N], triples_of[N], fours_over[N], triples_over[N];
struct Option { int value, odd; };
vector<Option> opts[3];
bool possible4[3][27];  // Four-set R is in [-21,5].
Sums unrestricted[9][9][9];
std::set<Key> representatives;
long long enumerated, passed, nodes;

void init() {
    for (int s=0; s<N; ++s) {
        if (s) weight[s] = weight[s/2] + s%2;
        int k = weight[s];
        if (k>4) continue;
        masks[k].push_back(s);
        for (int t=s; t; t=(t-1)&s) {
            if (weight[t]==2 && k>=3) pairs_of[s].push_back(t);
            if (weight[t]==3 && k==4) triples_of[s].push_back(t);
            if (weight[t]==2 && k==3) triples_over[t].push_back(s);
            if (weight[t]==3 && k==4) fours_over[t].push_back(s);
        }
    }
    for (int m=1; m<32; ++m) {
        pop[m] = pop[m/2] + m%2;
        low[m] = m%2 ? 0 : 1 + low[m/2];
    }
    for (int k : {3,4}) for (int j=0; j<3; ++j) {
        for (int x=0; x<=k; ++x) for (int y=0; y<=6; ++y) {
            int r = x%2 ? k-j : j;
            if ((x+4-2*r-y)%6) continue;
            int value = ((1<<x)-(1<<y))/3;
            if (k==4) possible4[j][value+offset] = true;
            else {
                bool seen = false;
                for (Option a : opts[j])
                    if (a.value==value && a.odd==x%2) seen = true;
                if (!seen) opts[j].push_back({value,x%2});
            }
        }
    }
    for (int j=0; j<3; ++j) require(opts[j].size()<=5);
    unrestricted[0][0][0].set(0);
    for (int a=0; a<=8; ++a) for (int b=0; b<=8-a; ++b)
        for (int c=0; c<=8-a-b; ++c) {
            if (!a && !b && !c) continue;
            int j = a ? 0 : (b ? 1 : 2);
            const Sums& prev = unrestricted[a-(j==0)][b-(j==1)][c-(j==2)];
            for (Option v : opts[j])
                unrestricted[a][b][c] |= prev << (v.value+offset);
        }
    R[0] = -5;
    for (int i=0; i<10; ++i) R[1<<i] = i ? -5 : -2;
}

// On pairs, x odd is equivalent to R=-2 with vertex 0 and R=0 otherwise.
bool odd_pair(int e) { return R[e]==((e&1) ? -2 : 0); }

void compute_labels() {
    for (int t : masks[3]) {
        int j=0;
        for (int e : pairs_of[t]) j += odd_pair(e);
        label[t] = j%3;
    }
}

// The cubic coefficient at t is R[t]-shift[t]. For each pair e,
// the sum of these coefficients through e is -2 times its coefficient.
bool pair_filter() {
    int shift[N];
    for (int t : masks[3]) {
        int v = R[0];
        for (int e : pairs_of[t]) v += R[e];
        for (int i=t; i; i&=i-1) v -= R[i&-i];
        shift[t] = v;
    }
    for (int e : masks[2]) {
        int a=e&-e;
        int z = -2*(R[e]-R[a]-R[e^a]+R[0]);
        int n[3]{};
        for (int t : triples_over[e]) {
            z += shift[t];
            ++n[label[t]];
        }
        target[e] = z + 8*offset;
        if (target[e]<0 || target[e]>=185 ||
            !unrestricted[n[0]][n[1]][n[2]][target[e]]) return false;
    }
    return true;
}

// Check the observed odd-edge shape before using it. Label the three
// disjoint blue edges consecutively, then the three other blue vertices.
Key canonical() {
    using Edge = array<int,2>;
    vector<Edge> edges;
    vector<int> rest;
    int covered=0;
    for (int e : masks[2]) if (odd_pair(e)) {
        if (e&1) rest.push_back(e^1);
        else edges.push_back({e&-e,e^(e&-e)});
        require((covered & (e & ~1))==0);
        covered |= e & ~1;
    }
    require(edges.size()==3 && rest.size()==3 && covered==N-2);
    std::sort(edges.begin(),edges.end());
    std::sort(rest.begin(),rest.end());
    Key best{};
    best.fill(100);
    do {
        for (int flip=0; flip<8; ++flip) {
            int p[10]{1};
            for (int i=0; i<3; ++i) {
                int j=(flip>>i)&1;
                p[2*i+1]=edges[i][j];
                p[2*i+2]=edges[i][1-j];
            }
            do {
                for (int i=0; i<3; ++i) p[7+i]=rest[i];
                Key key{};
                int k=0;
                for (int i=1; i<10; ++i) for (int j=0; j<i; ++j)
                    key[k++]=R[p[i]|p[j]];
                best=std::min(best,key);
            } while (std::next_permutation(rest.begin(),rest.end()));
        }
    } while (std::next_permutation(edges.begin(),edges.end()));
    return best;
}

vector<int> blue, mixed;
void select_mixed(int from, int left) {
    if (!left) {
        ++enumerated;
        if (pair_filter()) {
            ++passed;
            representatives.insert(canonical());
        }
        return;
    }
    for (int i=from; i+left<=int(mixed.size()); ++i) {
        R[mixed[i]]=-1;
        select_mixed(i+1,left-1);
        R[mixed[i]]=-4;
    }
}
void select_blue(int from, int d, int f, int g) {
    if (!d && !f) { select_mixed(0,g); return; }
    for (int i=from; i<int(blue.size()); ++i) {
        int e=blue[i];
        if (R[e]!=-5) continue;
        R[e]=d ? 1 : -20;
        if (d) select_blue(d==1 ? 0 : i+1,d-1,f,g);
        else select_blue(i+1,0,f-1,g);
        R[e]=-5;
    }
}
void generate(std::uint64_t bits, int d, int f, int g) {
    blue.clear();
    mixed.clear();
    int k=0;
    for (int i=1; i<10; ++i) for (int j=0; j<i; ++j) {
        int e=(1<<i)|(1<<j);
        if ((bits>>k)&1) R[e]=j ? 0 : -2;
        else if (j) { R[e]=-5; blue.push_back(e); }
        else { R[e]=-4; mixed.push_back(e); }
        ++k;
    }
    require(!(bits>>45) && d>=0 && f>=0 && g>=0 &&
            d<=36 && f<=36 && d+f<=int(blue.size()) && g<=int(mixed.size()));
    compute_labels(); // changing the even-pair values preserves all labels
    select_blue(0,d,f,g);
}

// Each triple domain is a bit mask over opts[label[t]].
using Domains = array<unsigned char,N>;
bool revise_pair(Domains& D, int e, int& changes) {
    const auto& triples=triples_over[e];
    Sums sums[9];
    sums[0].set(0);
    for (int i=0; i<8; ++i) {
        int t=triples[i];
        for (int m=D[t]; m; m&=m-1)
            sums[i+1] |= sums[i] << (opts[label[t]][low[m]].value+offset);
    }
    if (!sums[8][target[e]]) return false;
    Sums good;
    good.set(target[e]);
    for (int i=7; i>=0; --i) {
        int t=triples[i], valid=0;
        Sums next;
        for (int m=D[t]; m; m&=m-1) {
            int shift=opts[label[t]][low[m]].value+offset;
            Sums z=(good>>shift) & sums[i];
            if (z.any()) { valid |= m&-m; next |= z; }
        }
        if (valid!=D[t]) { D[t]=static_cast<unsigned char>(valid); ++changes; }
        good=next;
    }
    return true;
}

bool revise_four(Domains& D, int q, int& changes) {
    const auto& t=triples_of[q];
    int keep[4]{};
    for (int a=D[t[0]]; a; a&=a-1) {
        Option x=opts[label[t[0]]][low[a]];
        int r=four_base[q]+x.value;
        for (int b=D[t[1]]; b; b&=b-1) {
            Option y=opts[label[t[1]]][low[b]];
            int s=r+y.value, j=x.odd+y.odd;
            for (int c=D[t[2]]; c; c&=c-1) {
                Option z=opts[label[t[2]]][low[c]];
                int u=s+z.value, l=j+z.odd;
                for (int d=D[t[3]]; d; d&=d-1) {
                    Option w=opts[label[t[3]]][low[d]];
                    int v=u+w.value;
                    if (v< -21 || v>5 || !possible4[(l+w.odd)%3][v+offset]) continue;
                    keep[0]|=a&-a; keep[1]|=b&-b;
                    keep[2]|=c&-c; keep[3]|=d&-d;
                }
            }
        }
    }
    if (!keep[0]) return false;
    for (int i=0; i<4; ++i) if (D[t[i]]!=keep[i]) {
        D[t[i]]=static_cast<unsigned char>(keep[i]);
        ++changes;
    }
    return true;
}

int choose(const Domains& D) {
    int score[N]{};
    for (int e : masks[2]) {
        int free=0;
        for (int t : triples_over[e]) free += pop[D[t]]-1;
        for (int t : triples_over[e]) score[t]+=300/(free+1);
    }
    for (int q : masks[4]) {
        int free=0;
        for (int t : triples_of[q]) free += pop[D[t]]-1;
        for (int t : triples_of[q]) score[t]+=350/(free+1);
    }
    int best=100000, pick=0;
    for (int t : masks[3]) {
        int n=pop[D[t]], value=100*n-score[t];
        if (n>1 && value<best) { best=value; pick=t; }
    }
    return pick;
}

void visit(Domains D, int branch) {
    ++nodes;
    Domains old{};
    if (branch) { old=D; old[branch]=0; }
    array<bool,N> active{};
    for (;;) {
        for (int t : masks[3]) if (old[t]!=D[t]) {
            old[t]=D[t];
            for (int e : pairs_of[t]) active[e]=true;
            for (int q : fours_over[t]) active[q]=true;
        }
        int changes=0;
        for (int e : masks[2]) if (active[e]) {
            active[e]=false;
            if (!revise_pair(D,e,changes)) return;
        }
        for (int q : masks[4]) if (active[q]) {
            active[q]=false;
            if (!revise_four(D,q,changes)) return;
        }
        if (!changes) break;
    }
    int t=choose(D);
    // A fully assigned survivor would invalidate this elimination.
    require(t!=0);
    for (int m=D[t]; m; m&=m-1) {
        D[t]=static_cast<unsigned char>(m&-m);
        visit(D,t);
    }
}

void solve(const Key& key) {
    int k=0;
    for (int i=1; i<10; ++i) for (int j=0; j<i; ++j)
        R[(1<<i)|(1<<j)] = key[k++];
    compute_labels();
    require(pair_filter());
    for (int q : masks[4]) {
        int a=-R[0];
        for (int i=q; i; i&=i-1) a+=R[i&-i];
        for (int e : pairs_of[q]) a-=R[e];
        four_base[q]=a;
    }
    Domains D{};
    for (int t : masks[3])
        D[t]=static_cast<unsigned char>((1<<opts[label[t]].size())-1);
    visit(D,0);
}
}

int main() {
    init();
    std::uint64_t bits;
    int d,f,g,cases=0;
    while (std::cin>>bits) {
        require(bool(std::cin>>d>>f>>g));
        generate(bits,d,f,g);
        ++cases;
    }
    require(std::cin.eof() && cases>0);
    std::cout << "cases " << cases << " weighted " << enumerated
              << " filtered " << passed << " classes " << representatives.size()
              << std::endl;
    long long total=0, maximum=0;
    int i=0;
    for (const Key& key : representatives) {
        nodes=0;
        solve(key);
        std::cout << "class " << ++i << " nodes " << nodes << std::endl;
        total+=nodes;
        maximum=std::max(maximum,nodes);
    }
    std::cout << "total " << total << " maximum " << maximum << " survivors 0\n";
}
