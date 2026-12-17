// Caps (4,6) modulo 63: five blue coordinates standard through triples.
// Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
// C++17. Optional argument: number of workers. See fiveblue.md.
#include <algorithm>
#include <array>
#include <atomic>
#include <climits>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <thread>
#include <vector>

using namespace std;
static_assert(INT_MAX >= 2147483647);
void check(bool yes) {
    if (!yes) { fputs("verification failed\n", stderr); abort(); }
}

using Row = array<int,64>;
struct Cell { int x, f, g, r, t; };
struct Face {
    int w[256]{}, lo[256]{}, n[256]{}, sub[256][256]{};
    int power[63], choices[9][9][63]{}, mate[9][9][6]{};
    Cell c[256]{};
    Face() {
        fill(power, power+63, -1);
        for (int i=0; i<6; ++i) power[1<<i]=i;
        for (int s=1; s<256; ++s) {
            lo[s]=s&-s;
            w[s]=w[s/2]+(s&1);
            for (int v=s; v;) {
                v=(v-1)&s;
                sub[s][n[s]++]=v;
            }
        }
        for (int m=0; m<=8; ++m)
            for (int o=0; o<=m; ++o)
                for (int x=0; x<=min(5,m); ++x) {
                    int d=(x&1) ? m-o : o;
                    int y=(x+4-2*d+18)%6;
                    mate[m][o][x]=y;
                    if (y<=10-m)
                        choices[m][o][((1<<x)-(1<<y)+63)%63] |= 1<<x;
                }
    }
    // All proper submasks are ready. z stores sums of their coefficients.
    int prepare(int s, Cell &z, int &o) {
        int m=w[s];
        o=0;
        for (int i=s; i; i&=i-1) o+=c[s^lo[i]].x&1;
        z={};
        for (int j=0; j<n[s]; ++j) {
            const Cell &a=c[sub[s][j]];
            z.f+=a.f; z.g+=a.g; z.r+=a.r; z.t+=a.t;
        }
        if (m<4) return (2<<m)-1;
        int u=choices[m][o][(z.r%63+63)%63];
        if (m==4 || !u) return u;
        int x=power[(z.f%63+63)%63];
        if (x<0 || !(u&(1<<x))) return 0;
        int y=mate[m][o][x], g=1<<(m-x);
        if (m>=6 && (g-(1<<(10-m-y))-z.t)%63) return 0;
        if (m>=7 && (g-z.g)%63) return 0;
        return 1<<x;
    }
    void install(int s, int x, const Cell &z, int o) {
        int m=w[s], y=mate[m][o][x], f=1<<x, g=1<<(m-x);
        c[s]={x,f-z.f,g-z.g,f-(1<<y)-z.r,g-(1<<(10-m-y))-z.t};
    }
    void fix(int s, int x) {
        Cell z; int o;
        check(prepare(s,z,o)&(1<<x));
        install(s,x,z,o);
    }
    // Add masks from start through end-1. Sort exponents at start+2^i
    // only if the lower bits still have full permutation symmetry.
    vector<Row> leaves;
    int start, finish, first;
    bool ordered;
    void visit(int s) {
        if (s==finish) {
            Row a{};
            for (int i=start; i<finish; ++i) a[i-start]=c[i].x;
            leaves.push_back(a);
            return;
        }
        Cell z; int o, u=prepare(s,z,o);
        int d=s-start;
        if (!d && first>=0) u&=1<<first;
        if (ordered && d>1 && w[d]==1) u&=63<<c[start+d/2].x;
        for (; u; u&=u-1) {
            install(s,power[u&-u],z,o);
            visit(s+1);
        }
    }
    void extend(int a, int b, int x, bool sortBits) {
        start=a; finish=b; first=x; ordered=sortBits;
        leaves.clear(); visit(a);
    }
    void standardSix() {
        for (int s=0; s<64; ++s) fix(s,0);
        extend(64,128,0,true);
        check(leaves.empty());
        extend(64,128,1,false);
        int tally[3]{};
        for (const auto &v: leaves) {
            int sum=0;
            for (int s=0; s<64; ++s) if (w[s]==3) {
                int a=1<<v[s];
                for (int i=s; i; i&=i-1)
                    a+=(1<<v[lo[i]])-(1<<v[s^lo[i]]);
                sum+=a-(1<<v[0]);
            }
            check(sum==0 || sum==-2 || sum==-4);
            if (!sum) for (int x: v) check(x==1);
            ++tally[-sum/2];
        }
        check(tally[0]==1 && tally[1]==480 && tally[2]==960);
        printf("Six standard blues: seventh blue 0. Red scores 0,-2,-4: %d %d %d\n",
               tally[0], tally[1], tally[2]);
        for (int s=64; s<192; ++s) fix(s,1);
        extend(192,256,-1,true);
        check(leaves.size()==1);
        for (int x: leaves[0]) check(x==2);
        puts("Two reds: one standard row.");
    }
    vector<Row> bases() {
        for (int s=0; s<32; ++s) fix(s,0);
        extend(32,64,0,true);
        set<Row> reps;
        for (const Row &v: leaves) {
            Row best=v;
            array<int,5> p{1,2,4,8,16};
            do {
                Row a{};
                for (int i=0; i<32; ++i) {
                    int j=0;
                    for (int k=0; k<5; ++k) if (i>>k&1) j+=p[k];
                    a[i]=v[j];
                }
                best=max(best,a);
            } while (next_permutation(p.begin(),p.end()));
            reps.insert(best);
        }
        printf("Sorted extensions: %zu. Orbits: %zu.\n",leaves.size(),reps.size());
        check(leaves.size()==2560 && reps.size()==267);
        check(reps.erase(Row{})==1);
        return {reps.begin(),reps.end()};
    }
    bool adjacency(const Row &a,const Row &b,const Row &d,const Row &e) {
        for (int s=0; s<64; ++s) {
            int x=c[s].x;
            int t=((x^a[s])&1)+((x^b[s])&1)+((x^d[s])&1)+((x^e[s])&1);
            for (int j=1; j<64; j*=2) t+=(x^c[s^j].x)&1;
            if (t%3!=1) return false;
        }
        return true;
    }
    int nonstandard(const Row &v) {
        // Bit 0 is the sixth blue. Bits 1 through 5 are the fixed five.
        for (int s=0; s<64; ++s) fix(s,(s&1) ? v[s/2] : 0);
        extend(64,128,1,false);
        int m=(int)leaves.size();
        if (!m) return 0;
        check(m==1 || m==16);
        for (const Row &r: leaves) {
            int w0=0;
            for (int j=2; j<64; j*=2) w0+=r[j]!=1;
            if (!w0) {
                int bad=0;
                for (int s=0; s<32; ++s) if (w[s]==2) bad+=v[s]&1;
                check(bad==1);
                for (int s=0; s<32; ++s) check(r[2*s]==1);
                check(r[1]==1);
            } else check((w0==1 && r[1]==0) || (w0==2 && r[1]==1));
        }
        for (int i=0; i<m; ++i)
            for (int j=i; j<m; ++j)
                for (int k=j; k<m; ++k)
                    for (int l=k; l<m; ++l)
                        check(!adjacency(leaves[i],leaves[j],leaves[k],leaves[l]));
        return m;
    }
};
int main(int argc,char **argv) {
    int jobs=argc==2 ? atoi(argv[1]) : 1;
    if (argc>2 || jobs<1 || jobs>32) return 1;
    auto f=new Face;
    const auto reps=f->bases();
    delete f;
    vector<int> sizes(reps.size(),-1);
    atomic<int> cursor{0};
    vector<thread> pool;
    for (int j=0; j<jobs; ++j) pool.emplace_back([&] {
        auto g=new Face;
        for (;;) {
            int i=cursor++;
            if (i>=(int)reps.size()) break;
            sizes[i]=g->nonstandard(reps[i]);
        }
        delete g;
    });
    auto g=new Face;
    g->standardSix();
    delete g;
    for (auto &th: pool) th.join();
    for (int k: {0,1,16}) {
        int t=(int)count(sizes.begin(),sizes.end(),k);
        printf("Nonstandard orbits with %d red extensions: %d\n",k,t);
        check(t==(k==0 ? 264 : 1));
    }
    puts("Verified.");
}
