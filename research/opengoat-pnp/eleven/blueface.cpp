// C++17. The companion Python program verifies and supplies all inequality rows.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using Word = uint64_t;
using Value = int64_t;

void require(bool ok) {
    if (!ok) throw runtime_error("inconsistent blue-face calculation");
}

int size_of(int s) {
    int n = 0;
    while (s) { s &= s-1; ++n; }
    return n;
}

struct State {
    int f, t, r, pred, id;
};
vector<State> four[3], five[33], six[33];
int number[7][7][9];

void states() {
    int id = 0;
    for (int k=3; k<=6; ++k)
        for (int x=0; x<=k; ++x)
            for (int y=0; y<=11-k; ++y) {
                if ((x+y)%2 == 0) continue;
                const int p = (x+5-y)/2;
                const int pred = ((x%2 ? k-p : p)%3+3)%3;
                const int r = ((1<<x)+(1<<y))/3;
                const int t = ((1<<(k-x))-(1<<(11-k-y)))/3;
                number[k][x][y] = id;
                State s{1<<x,t,r,pred,id++};
                if (k == 4) {
                    require(r>=1 && r<=48);
                    four[pred].push_back(s);
                }
                if (k >= 5) {
                    require(r>=1 && r<=32);
                    (k==5 ? five[r] : six[r]).push_back(s);
                }
            }
    require(id==80);
    for (const auto &v : four) require(v.size()<=7);
}

struct Cut {
    int d;
    Value offset[4], weight[80][3];
};
vector<Cut> cuts;
vector<array<int,64>> marks[3];

void read_cuts() {
    int n;
    require(bool(cin >> n) && n>0);
    cuts.resize(n);
    for (auto &c : cuts) {
        require(bool(cin >> c.d) && (c.d==1 || c.d==2));
        for (auto &z : c.offset) require(bool(cin >> z));
        for (auto &row : c.weight) for (auto &z : row) require(bool(cin >> z));
    }
    for (int mask=1; mask<64; ++mask) {
        const int d = size_of(mask);
        if (d>2) continue;
        array<int,64> a{};
        for (int s=0; s<64; ++s) a[s] = size_of(s&mask);
        marks[d].push_back(a);
    }
}

// The only inputs used here are the 42 blue sets of size at least three.
int label[64];
vector<int> inputs;
int k;
Value trials, first_stage[4];

void screen() {
    ++trials;
    for (int i=2*k; i<2*k+2; ++i) {
        bool rejected = false;
        for (const auto &c : cuts) {
            if (c.d==2 && rejected) break;
            for (const auto &a : marks[c.d]) {
                Value z = c.offset[i];
                for (int s : inputs) z += c.weight[label[s]][a[s]];
                if (z<0) { rejected=true; break; }
            }
            if (rejected) {
                if (c.d==1) ++first_stage[i];
                break;
            }
        }
        require(rejected);
    }
}

// A quartet is indexed by its omitted pair. A quintet is indexed
// by its omitted vertex. The state on a quartet is stored as an
// index within the appropriate predecessor residue.
int cell[6][6], code[6][6], base[6], r5[6];
const State &quartet(int i,int j) { return four[cell[i][j]][code[i][j]]; }

void orient(int i, int f, int t) {
    if (f<6-i || f>32*(6-i)) return;
    if (i==6) {
        if (f || t) return;
        for (int a=0; a<6; ++a) for (int b=a+1; b<6; ++b)
            label[63^(1<<a)^(1<<b)] = quartet(a,b).id;
        screen();
        return;
    }
    for (const auto &w : five[r5[i]]) {
        label[63^(1<<i)] = w.id;
        orient(i+1,f-w.f,t-w.t);
    }
}

// The first three steps each specify a complete star in the omitted-pair
// graph. The base-seven key lists the previously specified incident edges.
struct Star {
    int choice[6], r5, f, t, r;
};
constexpr int power[4] = {1,7,49,343};
vector<Star> pool[3][49];
int key[3];

void stars(int i,int j,Star a,int prefix,int total) {
    if (j==6) {
        const int r = total+base[i];
        if (r>=1 && r<=32 && !five[r].empty()) {
            a.r5 = r;
            pool[i][prefix].push_back(a);
        }
        return;
    }
    if (i==j) { stars(i,j+1,a,prefix,total); return; }
    int b = 0;
    for (const auto &w : four[cell[i][j]]) {
        Star v = a;
        v.choice[j] = b;
        if (j>i) { v.f+=w.f; v.t+=w.t; v.r+=w.r; }
        stars(i,j+1,v,prefix+(j<i ? power[j]*b : 0),total+w.r);
        ++b;
    }
}

// The last three unknown edges are 34, 35 and 45. For each of the
// last three vertices and for the whole set, record a bit for each
// triangle compatible with the partial sum at that location.
struct Triangle {
    int x, y, z, add[4], f, t;
};
vector<Triangle> endings;
using Bits = array<Word,6>;
Bits allowed[4][384];
constexpr int bias = 160;

void triangles() {
    endings.clear();
    for (auto &row : allowed) for (auto &entry : row) entry.fill(0);
    const auto &a=four[cell[3][4]], &b=four[cell[3][5]], &c=four[cell[4][5]];
    for (int x=0; x<int(a.size()); ++x)
        for (int y=0; y<int(b.size()); ++y)
            for (int z=0; z<int(c.size()); ++z) {
                const auto &u=a[x], &v=b[y], &w=c[z];
                Triangle h{x,y,z,{u.r+v.r,u.r+w.r,v.r+w.r,u.r+v.r+w.r},
                           u.f+v.f+w.f,u.t+v.t+w.t};
                const int n = int(endings.size());
                endings.push_back(h);
                for (int j=0; j<4; ++j) for (int s=1; s<=32; ++s) {
                    if ((j<3 ? five[s] : six[s]).empty()) continue;
                    const int pos = bias+s-h.add[j];
                    require(0<=pos && pos<384 && n<384);
                    allowed[j][pos][n/64] |= Word(1)<<(n%64);
                }
            }
}

// Index of the least significant one in a nonzero word.
int first_bit(Word w) {
    int n=0;
    for (int j=32; j; j/=2)
        if ((w & ((Word(1)<<j)-1))==0) { w>>=j; n+=j; }
    return n;
}

void close_triangle(int f,int t,int r,const int *s) {
    const int p = r-220+14*k;
    if (p+144<1 || p+3>32) return;
    const auto &a=allowed[0][bias+s[3]], &b=allowed[1][bias+s[4]],
               &c=allowed[2][bias+s[5]], &d=allowed[3][bias+p];
    for (int j=0; j<6; ++j) {
        Word bits = a[j]&b[j]&c[j]&d[j];
        while (bits) {
            const auto &h = endings[64*j+first_bit(bits)];
            bits &= bits-1;
            for (int i=0; i<3; ++i) r5[i+3]=s[i+3]+h.add[i];
            code[3][4]=h.x; code[3][5]=h.y; code[4][5]=h.z;
            for (const auto &w : six[p+h.add[3]]) {
                label[63]=w.id;
                orient(0,f+h.f+w.f-13-7*k,t+h.t+w.t-21+21*k);
            }
        }
    }
}

void visit(int i,int f,int t,int r,const int *s) {
    if (i==3) { close_triangle(f,t,r,s); return; }
    for (const auto &v : pool[i][key[i]]) {
        if (r+v.r+3>252-14*k) continue;
        int next[6]{};
        for (int j=i+1; j<6; ++j) {
            code[i][j]=v.choice[j];
            if (j<3) key[j]+=power[i]*v.choice[j];
            else next[j]=s[j]+quartet(i,j).r;
        }
        r5[i]=v.r5;
        visit(i+1,f+v.f,t+v.t,r+v.r,next);
        for (int j=i+1; j<3; ++j) key[j]-=power[i]*v.choice[j];
    }
}

void pattern() {
    for (int s : inputs) if (size_of(s)==3) label[s]=number[3][0][5];
    for (int i=0; i<6; ++i) {
        base[i]=-44;
        for (int j=0; j<6; ++j) cell[i][j]=0;
    }
    for (int l=0; l<3+k; ++l) {
        int s;
        require(bool(cin >> s) && s>0 && s<64 && size_of(s)==3);
        label[s]=l<3 ? number[3][1][6] : number[3][3][2];
        for (int i=0; i<6; ++i) if (!(s&(1<<i))) {
            base[i]+=l<3 ? -11 : 7;
            for (int j=0; j<6; ++j) if (!(s&(1<<j))) ++cell[i][j];
        }
    }
    for (auto &row : cell) for (auto &x : row) x%=3;
    for (int i=0; i<3; ++i) {
        for (int j=0; j<power[i]; ++j) pool[i][j].clear();
        stars(i,0,Star{},0,0);
    }
    triangles();
    visit(0,0,0,0,base);
}

int main() {
    states();
    read_cuts();
    for (int s=1; s<64; ++s) if (size_of(s)>=3) inputs.push_back(s);
    require(inputs.size()==42);
    for (k=0; k<=1; ++k) {
        int n;
        require(bool(cin >> n) && n==(k ? 48 : 7));
        trials=0;
        for (int i=0; i<n; ++i) pattern();
        cout<<"k="<<k<<" patterns "<<n<<" faces "<<trials
            <<" rejected at one mark "<<first_stage[2*k]<<" "<<first_stage[2*k+1]<<endl;
        require(trials==(k ? 157616 : 3173));
    }
}
