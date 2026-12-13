// C++20. Run from thirdface.py, which verifies the weights and supplies the data.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;

void check(bool t) {
    if (!t) throw runtime_error("inconsistent blue face");
}
int wt(int s) { return popcount(unsigned(s)); }
int input() {
    int a;
    check(bool(cin>>a));
    return a;
}

struct State { int x, y, pred, f, r, t; };
int label[64], index_of[7][7][9];
vector<State> table;
vector<int> four[3], five[99], six[33];
vector<int> subsets;

void prepare() {
    for (int k=0; k<=6; ++k) for (int x=0; x<=k; ++x)
        for (int y=0; y<=11-k; ++y) {
            if ((x+y)%2==0) continue;
            int r=(x+5-y)/2;
            int p=((x%2 ? k-r : r)%3+3)%3;
            int R=((1<<x)+(1<<y))/3;
            int T=((1<<(k-x))-(1<<(11-k-y)))/3;
            int j=int(table.size());
            table.push_back({x,y,p,1<<x,R,T});
            if (y<9) index_of[k][x][y]=j;
            if (k==4) {
                check(R>=1 && R<=48);
                four[p].push_back(j);
            }
            if (k>=5) {
                check(R>=1 && R<=32);
                if (k==5) five[3*R+p].push_back(j);
                else six[R].push_back(j);
            }
        }
    check(table.size()==112);
    for (auto &v:four) check(v.size()<=7);
    for (int s=0; s<64; ++s) if (wt(s)>=2) subsets.push_back(s);
    check(subsets.size()==57);
}

using Value=int64_t;
struct Cut {
    int d;
    Value offset[13], coefficient[112][3];
};
vector<Cut> cuts;
vector<int> order;
vector<array<int,64>> marks[3];

void get_cuts(int n) {
    check(n>0);
    cuts.resize(n);
    for (int i=0; i<n; ++i) order.push_back(i);
    for (Cut &w:cuts) {
        w.d=input();
        check(w.d==1 || w.d==2);
        for (auto &a:w.offset) check(bool(cin>>a));
        for (auto &r:w.coefficient) for (auto &a:r) check(bool(cin>>a));
    }
    for (int m=1; m<64; ++m) if (wt(m)<=2) {
        array<int,64> row{};
        for (int s:subsets) row[s]=wt(s&m);
        marks[wt(m)].push_back(row);
    }
}

int divisions;
uint64_t total, cases;
void screen() {
    ++total;
    cases+=wt(divisions);
    int mask=divisions;
    for (size_t k=0; k<order.size(); ++k) {
        const Cut &w=cuts[order[k]];
        for (const auto &row:marks[w.d]) {
            Value sum=0;
            for (int s:subsets) sum+=w.coefficient[label[s]][row[s]];
            int bits=mask;
            while (bits) {
                int j=countr_zero(unsigned(bits));
                bits&=bits-1;
                if (sum+w.offset[j]<0) mask^=1<<j;
            }
            if (!mask) {
                // Move a useful cut forward for the next face.
                swap(order[k],order[k/2]);
                return;
            }
        }
    }
    throw runtime_error("unresolved face");
}

// A quartet is identified by the two vertices it omits, a quintet by one.
// The index in five is 3*R plus the odd predecessor count modulo three.
int base[6], R0,F0,T0;
int residue[6][6], quintet[6];
void orient(int i,int f,int t,int odd) {
    if (f<6-i || f>32*(6-i)) return;
    if (i==6) {
        if (f==0 && t==0 && table[label[63]].pred==odd%3) screen();
        return;
    }
    for (int id:five[quintet[i]]) {
        label[63^(1<<i)]=id;
        const State &u=table[id];
        orient(i+1,f-u.f,t-u.t,odd+u.x%2);
    }
}

constexpr int offset=210;
using Bits=array<uint64_t,6>;
Bits allowed[4][400][3];
struct Triangle { int id[3], add[4], parity[3], f,t; };
vector<Triangle> triangles;

void endings() {
    triangles.clear();
    for (auto &a:allowed) for (auto &b:a) for (auto &w:b) w.fill(0);
    for (int a:four[residue[3][4]]) for (int b:four[residue[3][5]])
        for (int c:four[residue[4][5]]) {
            int j=int(triangles.size());
            check(j<384);
            State u=table[a],v=table[b],w=table[c];
            Triangle h{{a,b,c},{u.r+v.r,u.r+w.r,v.r+w.r,u.r+v.r+w.r},
                       {u.x%2+v.x%2,u.x%2+w.x%2,v.x%2+w.x%2},
                       u.f+v.f+w.f,u.t+v.t+w.t};
            triangles.push_back(h);
            for (int i=0; i<4; ++i) for (int r=1; r<=32; ++r)
                for (int p=0; p<(i==3 ? 1 : 3); ++p) {
                    if (i==3 ? six[r].empty() : five[3*r+(p+h.parity[i])%3].empty()) continue;
                    int k=offset+r-h.add[i];
                    check(k>=0 && k<400);
                    allowed[i][k][p][j/64]|=uint64_t(1)<<(j%64);
                }
        }
}

struct Star { int digit[6],r,f,t,index; };
vector<Star> pool[3][49];
int key[3];
constexpr int power[]={1,7,49};

// Store each complete star where the quintet at its center can be assigned.
// The key consists of the previously specified edges in base seven.
void stars(int i,int j,Star s,int prefix,int r,int odd) {
    if (j==6) {
        if (r>=1 && r<=32 && !five[3*r+odd%3].empty()) {
            s.index=3*r+odd%3;
            pool[i][prefix].push_back(s);
        }
        return;
    }
    if (i==j) { stars(i,j+1,s,prefix,r,odd); return; }
    int c=0;
    for (int id:four[residue[i][j]]) {
        Star a=s;
        a.digit[j]=c;
        const State &u=table[id];
        if (j>i) { a.r+=u.r; a.f+=u.f; a.t+=u.t; }
        stars(i,j+1,a,prefix+(i>j ? power[j]*c : 0),r+u.r,odd+u.x%2);
        ++c;
    }
}

struct Partial { int r[3],odd[3]; };

void close_triangle(int r,int f,int t,const Partial &z) {
    if (r+144<1 || r+3>32) return;
    for (int j=0; j<3; ++j) if (z.r[j]<-95 || z.r[j]>30) return;
    const auto &a=allowed[0][offset+z.r[0]][z.odd[0]%3];
    const auto &b=allowed[1][offset+z.r[1]][z.odd[1]%3];
    const auto &c=allowed[2][offset+z.r[2]][z.odd[2]%3];
    const auto &d=allowed[3][offset+r][0];
    for (int k=0; k<6; ++k) {
        auto mask=a[k]&b[k]&c[k]&d[k];
        while (mask) {
            const Triangle &h=triangles[64*k+countr_zero(mask)];
            mask&=mask-1;
            label[63^8^16]=h.id[0];
            label[63^8^32]=h.id[1];
            label[63^16^32]=h.id[2];
            for (int j=0; j<3; ++j)
                quintet[3+j]=3*(z.r[j]+h.add[j])+(z.odd[j]+h.parity[j])%3;
            for (int id:six[r+h.add[3]]) {
                label[63]=id;
                orient(0,f+h.f+table[id].f,t+h.t+table[id].t,0);
            }
        }
    }
}

void visit(int i,int r,int f,int t,Partial z) {
    if (i==3) { close_triangle(r,f,t,z); return; }
    for (const Star &s:pool[i][key[i]]) {
        if (r+s.r+3>32) continue;
        quintet[i]=s.index;
        auto a=z;
        for (int j=i+1; j<6; ++j) {
            int id=four[residue[i][j]][s.digit[j]];
            label[63^(1<<i)^(1<<j)]=id;
            if (j<3) key[j]+=power[i]*s.digit[j];
            else {
                a.r[j-3]+=table[id].r;
                a.odd[j-3]+=table[id].x%2;
            }
        }
        visit(i+1,r+s.r,f+s.f,t+s.t,a);
        for (int j=i+1; j<3; ++j) key[j]-=power[i]*s.digit[j];
    }
}

void pattern() {
    divisions=input();
    check(divisions>0 && divisions<(1<<13));
    int n=input(),l=input();
    for (int s=0; s<64; ++s) if (wt(s)<=3) label[s]=index_of[wt(s)][0][5];
    label[input()]=index_of[2][2][1];
    label[input()]=index_of[3][1][6];
    for (int j=0; j<3-l; ++j) label[input()]=index_of[3][1][0];
    for (int j=0; j<n+l-1; ++j) label[input()]=index_of[3][3][2];
    F0=T0=R0=0;
    fill_n(base,6,0);
    for (auto &v:residue) fill_n(v,6,0);
    for (int s=0; s<64; ++s) if (wt(s)<=3) {
        int k=wt(s), sign=k%2 ? -1 : 1;
        const State &u=table[label[s]];
        F0+=sign*u.f;
        T0+=sign*u.t;
        R0+=sign*(5-k)*u.r;
        for (int i=0; i<6; ++i) if (!(s>>i&1)) {
            base[i]+=sign*u.r;
            if (k==3) for (int j=0; j<6; ++j) if (!(s>>j&1)) residue[i][j]+=u.x%2;
        }
    }
    for (auto &v:residue) for (int &j:v) j%=3;
    for (int i=0; i<3; ++i) {
        for (auto &u:pool[i]) u.clear();
        stars(i,0,Star{},0,base[i],0);
    }
    endings();
    visit(0,R0,F0,T0,Partial{{base[3],base[4],base[5]},{0,0,0}});
}

int main() {
    prepare();
    int nc=input(),nt=input();
    check(nt>0 && nt<=120);
    get_cuts(nc);
    for (int j=1; j<=nt; ++j) {
        pattern();
        if (j%10==0) cout<<"patterns "<<j<<" faces "<<total<<" cases "<<cases<<endl;
    }
}
