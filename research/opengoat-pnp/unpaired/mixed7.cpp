// All one-red six-blue restrictions in dimension ten, caps (4,6) modulo 63.
// Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
// See mixed7.md for the reduction, symmetries and output columns.
// Use C++17, 32-bit or wider int. With no arguments this uses one worker.
#include <algorithm>
#include <atomic>
#include <climits>
#include <thread>

#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;
// One representative exponent, four Moebius coefficients and the raw
// reflected difference. A block runs over all subsets of the first triple.
struct Cell {
    int h, f, g, r, t, R;
};
struct Block {
    Cell a[8];
};
using Count = unsigned long long;
// Transforms on the three anchor bits. See Section 2 of the proof.
struct Layer {
    int u[8]{};
    int f[8]{},r[8]{},t{};
    void load(const Cell *a, int d) {
        int P[8]{},Q[8]{},T[8]{};
        for (int i=0;i<8;i++) {
            u[i]=a[i].h;
            P[i]=1<<u[i];
            Q[i]=a[i].R/3;
            int m=d+((i&1)!=0)+((i&2)!=0)+((i&4)!=0);
            T[i]=(1<<m)/P[i] - (1<<(10-m))/(P[i]-a[i].R);
        }
        for(int i=0;i<8;i++) {
            r[i]=Q[i]-Q[0];
            f[i]=P[i]-P[0];
            for(int j=1;j<=4;j*=2) if(i&j) f[i]-=P[j]-P[0];
            t+=((i==1||i==2||i==4||i==7)?1:-1)*T[i];
        }
    }
};
struct Edge {
    unsigned char u[8],r[8],f[8],t;
    void init(const Layer &a, const Layer &v, const Layer &w) {
        for(int i=0;i<8;i++){
            u[i]=(unsigned char)a.u[i];
            r[i]=(unsigned char)((a.r[i]-11*(v.r[i]+w.r[i])+2100)%21);
            f[i]=(unsigned char)((a.f[i]-32*(v.f[i]+w.f[i])+63000)%63);
        }
        t=(unsigned char)((a.t-32*(v.t+w.t)+6300000)%63);
    }
};
struct Link {int b,begin,end;};
struct XYZ {
    int allow;
    int v[4];
};

struct Search {
    int rank0;
    int w[128]{}, lo[128]{}, odd[128]{}, subset[128][128]{}, masks[128]{};
    Cell c[128]{};
    int allowed[10][10][63]{}, inv[63]{}, mate[10][10][6]{};
    vector<Block> V;
    vector<Layer> layer;
    Layer base;
    vector<Edge> E;
    vector<vector<Link>> adj;
    XYZ zeta[4][4][101]{};
    int r3[4][4]{};
    int nv;
    Count counts[12]{}, tested[12]{};
    // One red, two blues. x is the blue pair. Sort the two mixed exponents.
    int rank(int x, int y, int z, int h) {
        int i=min(y,z),j=max(y,z);return 4*(9*i+3*j+x)+h;
    }
    Search() {
        fill(inv, inv + 63, -1);
        for (int x = 0; x < 6; x++) {
            inv[1ull << x] = x;
        }
        for (int i = 1; i < 128; i++) {
            w[i] = w[i >> 1] + (i & 1);
            lo[i] = i & -i;
        }
        for (int s = 1; s < 128; s++)
            for (int v = s; v;) {
                v = (v - 1) & s;
                subset[s][masks[s]++] = v;
            }
        for (int m = 0; m <= 7; m++)
            for (int o = 0; o <= m; o++)
                for (int x = 0; x <= min(5, m); x++) {
                    int y = (x + 4 - 2 * ((x & 1) ? m - o : o) + 18) % 6;
                    mate[m][o][x] = y;
                    if (y <= 10 - m)
                        allowed[m][o][((1 << x) - (1 << y) + 63) % 63] |= 1 << x;
                }
    }
    // On entry all strict submasks have been assigned. Return a bitset
    // of possible values of the exponent, plus the four coefficient sums.
    int opt(int s, Cell &z) {
        int m = w[s], o = 0;
        for (int v = s; v; v &= v - 1)
            o += c[s ^ lo[v]].h & 1;
        odd[s] = o;
        z = {};
        for (int j = 0; j < masks[s]; j++) {
            auto &b = c[subset[s][j]];
            z.f += b.f;
            z.g += b.g;
            z.r += b.r;
            z.t += b.t;
        }
        if (m < 4)
            return (2 << m) - 1;
        int u = allowed[m][o][(z.r % 63 + 63) % 63];
        if (m > 4 && u) {
            int x = inv[(z.f % 63 + 63) % 63];
            if (x < 0 || !(u & (1 << x)))
                return 0;
            int y = mate[m][o][x];
            if (m > 5 && ((1 << (m - x)) - (1 << (10 - m - y)) - z.t) % 63)
                return 0;
            if (m > 6 && ((1 << (m - x)) - z.g) % 63)
                return 0;
            return 1 << x;
        }
        return u;
    }
    // Install one choice, enforcing the ordering on triples containing the red.
    bool put(int s, int x, const Cell &z) {
        int m = w[s], y = mate[m][odd[s]][x];
        if (m==3 && s>=8 && (s&4)) {
            int a=lo[s-4],b=s-4-a;
            if(rank(c[a+b].h,c[4+a].h,c[4+b].h,x)<rank0)return false;
        }
        int f = 1 << x, g = 1 << (m - x);
        c[s] = {x,
                f - z.f,
                g - z.g,
                f - (1 << y) - z.r,
                g - (1 << (10 - m - y)) - z.t,
                f - (1 << y)};
        return true;
    }
    void act(int s, int x) {
        Cell z;
        int u = opt(s, z);
        if (!(u & (1 << x)) || !put(s, x, z))
            abort();
    }

    void tables(){
        for(int o=0;o<4;o++)for(int a=0;a<4;a++)for(int D=0;D<=100;D++){
            XYZ &q=zeta[o][a][D];
            for(int x=0;x<4;x++){
                r3[o][x]=((1<<x)-(1<<mate[3][o][x]))/3;
                q.v[x]=allowed[4][a+(x&1)][3*((D+r3[o][x]+21)%21)];
                if(q.v[x])q.allow|=1<<x;
            }
        }
    }
    void generate(int s,int end,int i,int j) {
        if(s==end) {
            if(s==16) {
                Block b;
                for(int k=0;k<8;k++)b.a[k]=c[8+k];
                V.push_back(b);
                Layer l;
                l.load(b.a,1);
                layer.push_back(l);
            }else{
                Layer l;
                l.load(c+24,2);
                Edge e{};
                e.init(l,layer[i],layer[j]);
                if(E.size()>=INT_MAX)abort();
                E.push_back(e);endpoint.emplace_back(i,j);
            }
            return;
        }
        Cell z;
        int u=opt(s,z);
        if(s==8)u&=1;
        for(;u;u&=u-1){
            if(put(s,inv[u&-u],z))generate(s+1,end,i,j);
        }
    }
    int pred5(int i,int fx,int R,int o,const Edge &a,const Edge &b,const Edge &d){
        int x=inv[(a.f[i]+b.f[i]+d.f[i]+base.f[i]+fx+252)%63];
        if(x<0)return -1;
        int v=(a.u[i]&1)+(b.u[i]&1)+(d.u[i]&1)+o;
        int r=((1<<x)-(1<<mate[5][v][x]))/3;
        return (a.r[i]+b.r[i]+d.r[i]+base.r[i]+R-r)%21==0 ? x : -1;
    }

    struct Face6 {
        int ab,ac,bc,p;
        bool operator<(const Face6 &b)const{
            if (ab!=b.ab) return ab<b.ab;
            if (ac!=b.ac) return ac<b.ac;
            return bc<b.bc;
        }
    };
    vector<Face6> faces;
    vector<pair<int,int>> endpoint;
    void finalfill(int s) {
        if(s==128) {
            ++counts[7];
            char repr[129];
            for (int i=0;i<128;i++) repr[i]=(char)('0'+c[i].h);
            repr[128]=0;
            printf("leaf %d %s\n",rank0,repr);
            return;
        }
        Cell z;
        for(int u=opt(s,z);u;u&=u-1) {
            if(put(s,inv[u&-u],z))finalfill(s+1);
        }
    }
    void join4(const Face6 &x,const Face6 &y,const Face6 &z,const Face6 &w) {
        ++counts[9];
        int a=endpoint[x.ab].first,b=endpoint[x.ab].second;
        int c0=endpoint[x.ac].second,d=endpoint[y.ac].second;
        int q[120]={};
        auto vx=[&](int m,int v){for(int i=0;i<8;i++)q[m+i]=V[v].a[i].h;};
        auto ed=[&](int m,int e){for(int i=0;i<8;i++)q[m+i]=E[e].u[i];};
        auto tr=[&](int m,int t){for(int i=0;i<8;i++)q[m+i]=(t>>(3*i))&7;};
        vx(8,a);vx(16,b);vx(32,c0);vx(64,d);
        ed(24,x.ab);ed(40,x.ac);ed(48,x.bc);
        ed(72,y.ac);ed(80,y.bc);ed(96,z.bc);
        tr(56,x.p);tr(88,y.p);tr(104,z.p);tr(112,w.p);
        for(int i=8;i<120;i++) act(i,q[i]);
        finalfill(120);
    }
    void finish(){
        sort(faces.begin(),faces.end());
        const auto end=faces.end();
        for(auto lo=faces.begin();lo!=end;) {
            auto hi=lo;
            while(hi!=end && hi->ab==lo->ab)++hi;
            for(auto i=lo;i!=hi;++i)for(auto j=lo;j!=hi;++j){
                ++counts[8];
                auto z=lower_bound(faces.begin(),end,Face6{i->ac,j->ac,-1,0});
                for(;z!=end && z->ab==i->ac && z->ac==j->ac;++z){
                    auto w=lower_bound(faces.begin(),end,Face6{i->bc,j->bc,z->bc,0});
                    for(;w!=end && w->ab==i->bc && w->ac==j->bc && w->bc==z->bc;++w)
                        join4(*i,*j,*z,*w);
                }
            }
            lo=hi;
        }
        printf("done %d %d %zu %llu %zu %llu %llu %llu\n",rank0,nv,E.size(),tested[4],faces.size(),counts[8],counts[9],counts[7]);
        fflush(stdout);
    }

    void save(const Edge &a,const Edge &b,const Edge &d,int x0,int x1,int x2,int x3,int x4,int x5,int x6,int x7){
        int p=x0|(x1<<3)|(x2<<6)|(x3<<9)|(x4<<12)|(x5<<15)|(x6<<18)|(x7<<21);
        faces.push_back({int(&a-E.data()),int(&d-E.data()),int(&b-E.data()),p});
    }
    void combine(const Edge &a,const Edge &b,const Edge &d) {
        int o=(a.u[0]&1)+(b.u[0]&1)+(d.u[0]&1);
        int u=15;
        auto opts=[&](int i)->const XYZ&{
            int p=(a.u[i]&1)+(b.u[i]&1)+(d.u[i]&1);
            return zeta[o][p][21+base.r[i]+a.r[i]+b.r[i]+d.r[i]];
        };
        auto &l1=opts(1); u&=l1.allow; if(!u)return;
        auto &l2=opts(2); u&=l2.allow; if(!u)return;
        auto &l4=opts(4); u&=l4.allow;
        for(;u;u&=u-1) {
            int x0=inv[u&-u],R=r3[o][x0];
            for(int j=l1.v[x0];j;j&=j-1){
                int x1=inv[j&-j];
                for(int k=l2.v[x0];k;k&=k-1){
                    int x2=inv[k&-k];
                    int x3=pred5(3,(1<<x1)+(1<<x2)-(1<<x0),R,(x1&1)+(x2&1),a,b,d);
                    if(x3<0)continue;
                    for(int i=l4.v[x0];i;i&=i-1){
                        int x4=inv[i&-i];
                        int x5=pred5(5,(1<<x1)+(1<<x4)-(1<<x0),R,(x1&1)+(x4&1),a,b,d);
                        if(x5<0)continue;
                        int x6=pred5(6,(1<<x2)+(1<<x4)-(1<<x0),R,(x2&1)+(x4&1),a,b,d);
                        if(x6<0)continue;
                        int x7=inv[(a.f[7]+b.f[7]+d.f[7]+base.f[7]+(1<<x1)+(1<<x2)+(1<<x4)-(2<<x0)+252)%63];
                        if(x7<0)continue;
                        int p=(a.u[7]&1)+(b.u[7]&1)+(d.u[7]&1)+(x3&1)+(x5&1)+(x6&1);
                        int y=mate[6][p][x7];
                        if(y>4 || (a.r[7]+b.r[7]+d.r[7]+base.r[7]+R-((1<<x7)-(1<<y))/3)%21)continue;
                        auto T=[&](int i,int m,int x,int q) {
                            int v=(a.u[i]&1)+(b.u[i]&1)+(d.u[i]&1)+q;
                            int y=mate[m][v][x];
                            return (1<<(m-x))-(1<<(10-m-y));
                        };
                        int t=T(7,6,x7,(x3&1)+(x5&1)+(x6&1))
                              -T(3,5,x3,(x1&1)+(x2&1))-T(5,5,x5,(x1&1)+(x4&1))-T(6,5,x6,(x2&1)+(x4&1))
                              +T(1,4,x1,x0&1)+T(2,4,x2,x0&1)+T(4,4,x4,x0&1)-T(0,3,x0,0);
                        if((t-base.t-a.t-b.t-d.t)%63)continue;
                        save(a,b,d,x0,x1,x2,x3,x4,x5,x6,x7);
                    }
                }
            }
        }
    }
    void run(int x,int y,int z,int t){
        rank0=rank(x,y,z,t);
        tables();
        act(0,0);act(1,0);act(2,0);act(3,x);
        act(4,1);act(5,y);act(6,z);act(7,t);
        base.load(c,0);
        generate(8,16,0,0);
        if(V.size()>17280)abort();
        nv=(int)V.size();
        vector<int> offsets(nv*nv,-1);
        E.reserve(1500000);
        adj.resize(nv);
        for(int i=0;i<nv;i++){
            copy(V[i].a,V[i].a+8,c+8);
            for(int j=i;j<nv;j++){
                copy(V[j].a,V[j].a+8,c+16);
                int start=(int)E.size();
                generate(24,32,i,j);
                int end=(int)E.size();
                if(start<end){
                    offsets[i*nv+j]=(int)adj[i].size();
                    adj[i].push_back({j,start,end});
                }
            }
        }
        for(int i=0;i<nv;i++)for(auto A:adj[i]) {
            int j=A.b;
            for(auto B:adj[j]){
                int k=B.b;
                int h=offsets[i*nv+k];
                if(h<0)continue;
                Link D=adj[i][h];
                tested[4]+=1ull*(A.end-A.begin)*(B.end-B.begin)*(D.end-D.begin);
                for(int ai=A.begin;ai<A.end;ai++)
                 for(int bi=B.begin;bi<B.end;bi++)
                  for(int di=D.begin;di<D.end;di++)
                    combine(E[ai],E[bi],E[di]);
            }
        }
        finish();
    }
};
struct Task { int x,y,z,t,priority; };
int main(int argc, char **argv) {
    static_assert(INT_MAX>=2147483647);
    int jobs=argc==2?atoi(argv[1]):1;
    if(argc>2 || jobs<1 || jobs>32) return 1;
    vector<Task> tasks;
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=y;z<3;z++)for(int t=0;t<4;t++){
        int rank=4*(9*y+3*z+x)+t;
        // Schedule the largest cases early. Every rank is checked.
        int p=rank==49 || rank==12 ? 2 : (rank==62 || rank==96);
        tasks.push_back({x,y,z,t,p});
    }
    stable_sort(tasks.begin(),tasks.end(),[](Task i, Task j){return i.priority>j.priority;});
    atomic<int> next{0},finished{0};
    atomic<Count> leaves{0};
    vector<thread> pool;
    auto worker=[&](){
        for(;;){
            int i=next++;
            if(i>=(int)tasks.size())break;
            auto t=tasks[i];
            Search* a=new Search;
            a->run(t.x,t.y,t.z,t.t);
            leaves+=a->counts[7];++finished;
            delete a;
        }
    };
    for(int j=0;j<jobs;j++)pool.emplace_back(worker);
    for(auto &t:pool)t.join();
    if(finished!=72 || !leaves)return 2;
    printf("Complete %d %llu\n",(int)finished,(Count)leaves);
}
