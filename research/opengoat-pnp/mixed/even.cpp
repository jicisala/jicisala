// Exact checks for the even red-pair case. C++17, no input files.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using Vec = array<int,10>;
constexpr int edges[] = {3,5,6,9,10,12};
constexpr int triples[] = {7,11,13,14};
struct State { int x,y,r; };
vector<State> states[7][3];
int wt[32];
vector<array<int,16>> perms;
void require(bool b) {
    if (!b) throw logic_error("an unexpected configuration survived");
}

struct Form {
    int terms=0, index[4]{}, sign[4]{};
    int operator()(const Vec &v) const {
        int a=0;
        for (int i=0; i<terms; ++i) a+=sign[i]*v[index[i]];
        return a;
    }
};
vector<Form> forms[5];
void listForms(int start, Form f) {
    if (f.terms) forms[f.terms].push_back(f);
    if (f.terms==4) return;
    for (int i=start; i<10; ++i) for (int s : {1,-1}) {
        if (!f.terms && s<0) continue;
        Form g=f;
        g.index[g.terms]=i;
        g.sign[g.terms++]=s;
        listForms(i+1,g);
    }
}

void prepare() {
    for (int i=1; i<32; ++i) wt[i]=wt[i/2]+i%2;
    for (int k=0; k<=6; ++k) for (int j=0; j<3; ++j)
        for (int x=0; x<=k; ++x) for (int y=0; y<=8; ++y) {
            int r=x%2 ? k-j : j;
            if ((y-x-4+2*r)%6==0)
                states[k][j].push_back({x,y,((1<<x)-(1<<y))/3});
        }
    int p[]={1,2,4,8};
    do {
        array<int,16> a{};
        for (int s=0; s<16; ++s)
            for (int i=0; i<4; ++i) if (s>>i&1) a[s]|=p[i];
        perms.push_back(a);
    } while (next_permutation(p,p+4));
    listForms(0,Form{});
}

struct Exceptional {
    int code[32], odd[32], f[32], rho[32];
    Vec target;
    vector<Vec> columns;
    int bases=0, after[5]={}, total=0;

    bool shrink(int width) {
        bool changed;
        do {
            changed=false;
            for (auto &form : forms[width]) {
                if (columns.empty()) return false;
                int lo=form(columns.front()), hi=lo;
                for (auto &z : columns) {
                    int v=form(z);
                    lo=min(lo,v);
                    hi=max(hi,v);
                }
                if (lo<0 && hi>0) continue;
                int value=form(target);
                auto end=remove_if(columns.begin(),columns.end(),[&](const Vec &z){
                    int v=form(z);
                    return (lo>=0 && v>value) || (hi<=0 && v<value);
                });
                if (end!=columns.end()) {
                    columns.erase(end,columns.end());
                    changed=true;
                }
            }
        } while (changed);
        return !columns.empty();
    }
    void testBase() {
        bool exceptional=false;
        for (int e : edges) if (rho[e]!=-1) exceptional=true;
        if (!exceptional) return;
        for (auto &p : perms)
            for (int i=0; i<16; ++i) if (code[p[i]]!=code[i]) {
                if (code[p[i]]<code[i]) return;
                break;
            }
        int j=0;
        for (int e : edges) {
            int v=-2*rho[e];
            for (int t : triples) if ((t&e)==e) v-=rho[t];
            if (rho[e]==-1 && v>0) return;
            if (rho[e]==-85 && v!=0 && v!=63 && v!=76 && v!=82 && v!=84) return;
            target[j++]=v;
        }
        for (int t : triples) target[j++]=3*rho[t]-2*f[t]-f[15];
        require(target!=Vec{});
        ++bases;
        columns.clear();
        visit(16,32);
        total+=int(columns.size());
        if (columns.empty()) return;
        ++after[0];
        for (int w=1; w<=4; ++w) {
            if (!shrink(w)) return;
            ++after[w];
        }
        require(false);
    }
    void visit(int s,int end) {
        if (s==end) {
            if (s==16) testBase();
            else {
                int j=0;
                Vec v;
                for (int e : edges) v[j++]=rho[16+e];
                for (int d : triples) v[j++]=f[16+d];
                columns.push_back(v);
            }
            return;
        }
        int k=wt[s],j=0,R=0,F=0;
        for (int m=s; m; m&=m-1) j+=odd[s^(m&-m)];
        if (s) for (int t=(s-1)&s;; t=(t-1)&s) {
            F+=f[t];
            R+=rho[t];
            if (!t) break;
        }
        for (auto z : states[k][j%3]) {
            if (k==1 && z.x!=(s<16)) continue;
            if (k==2 && z.x%2!=(s>=16)) continue;
            if (k>=4 && R!=z.r) continue;
            if (k>=5 && F!=(1<<z.x)) continue;
            code[s]=9*z.x+z.y;
            odd[s]=z.x%2;
            f[s]=(1<<z.x)-F;
            rho[s]=z.r-R;
            visit(s+1,end);
        }
    }
};

// In an ordinary base, a slice with two fixed blue coordinates has
// an affine displacement in R. Test the possible red differences of F.
constexpr int standard[] = {-5,-2,0,2,5};
struct Ordinary {
    int x[16], delta[16], f[16], count=0;
    void visit(int s) {
        if (s==16) {
            int sum=0;
            for (int t : triples) {
                if ((f[t]-1)%3) return;
                sum+=(f[t]-1)/3;
            }
            if (sum%2 || sum<0 || sum>12) return;
            int m=sum/2;
            if (f[15]!=1-3*m) return;
            int l=max(0,m-3), h=min(3,m);
            for (int t : triples) {
                int q=(f[t]-1)/3;
                if (q<2*l-h || q>2*h-l) return;
            }
            ++count;
            for (int z : delta) require(z==0);
            for (int e : edges) require(x[e]<4);
            return;
        }
        int k=wt[s],j=2*(k%2),F=0,L=0;
        for (int m=s; m; m&=m-1) j+=x[s^(m&-m)]%2;
        if (s) for (int t=(s-1)&s;; t=(t-1)&s) {
            F+=f[t];
            if (!t) break;
        }
        if (k>=2) {
            L=-(k-1)*delta[0];
            for (int m=s; m; m&=m-1) L+=delta[m&-m];
        }
        for (auto z : states[2+k][j%3]) {
            if (k>=2 && z.r-standard[k]!=L) continue;
            delta[s]=z.r-standard[k];
            x[s]=z.x;
            f[s]=(1<<z.x)-F;
            visit(s+1);
        }
    }
};

int main() {
    prepare();
    Exceptional e{};
    e.visit(0,16);
    cout<<"exceptional bases "<<e.bases<<" columns "<<e.total<<'\n';
    cout<<"nonempty bases before and after each width";
    for (int n : e.after) cout<<' '<<n;
    cout<<'\n';
    Ordinary a{};
    a.visit(0);
    cout<<"ordinary two-blue slices "<<a.count<<'\n';
    // A three-blue displacement is constant across red subsets.
    for (auto z : states[3][0]) {
        bool possible=true;
        for (int i=1; i<=2; ++i) {
            bool found=false;
            for (int j=0; j<3; ++j) for (auto v : states[3+i][j])
                if (v.r==standard[i]+z.r-standard[0]) found=true;
            if (!found) possible=false;
        }
        if (possible) require(z.r==standard[0]);
    }
}
