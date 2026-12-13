// Exhaust the one-red and two-red sign constraints for smallblue.py.
// Compile with a C++20 compiler. Use 'single' and 'pair' modes.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

namespace solo {
using Mask=uint64_t;
struct Check {
    Mask base,allowed[3][512]{};
    int bad;
};
vector<Check> tests[3];


// Stages use six old points, then one fresh point, then both.
void prepare(){
    const int quads[]={15,51,85,105,150,170,204,240};
    for(unsigned y=0;y<256;++y){
        int s=popcount(y);
        if(s<5 || s%3==1)continue;
        int r=(y>>6)==3 ? 2 : y>=64 ? 1 : 0;
        int off=r==0?0:r==1?20:50;
        int size=r==0?(1<<20):r==1?(1<<15):64;
        Check a{};
        // Exclude p = q + 2(4-s) modulo three.
        a.bad=2*(10-s);
        for(unsigned q:quads)if((q&y)==q)a.bad++;
        unsigned t=0;
        for(unsigned u=0;u<256;++u)if(popcount(u)==3)
            a.base |= Mask((u&y)==u) << (t++);
        if(r){
            auto mask=a.base>>((y>>6)==2?35:off);
            for(int g=0;g<size;g++)
               for(int j=0;j<3;j++)
                  if(popcount(mask&g)%3!=j)a.allowed[j][g>>6]|=Mask(1)<<(g&63);
        }
        tests[r].push_back(a);
    }
}
// The first two stages add fifteen triples each. The last adds six.
void go(int k,Mask h){
    if(k==3){
        cout<<h<<'\n';
        return;
    }
    int n=k<=1?512:1;
    Mask b[512];
    fill_n(b,n,~Mask(0));
    for(auto& t:tests[k==2?2:1]){
        if(k!=2 && ((t.base>>35)!=0)!=(k==1))continue;
        int bad=(t.bad+60-popcount(t.base&h))%3;
        for(int j=0;j<n;j++)b[j]&=t.allowed[bad][j];
        if(n==1&&!b[0])return;
    }
    for(int j=0;j<n;j++)
        for(Mask w=b[j];w;w&=w-1)
            go(k+1,h|(Mask(j*64+countr_zero(w))<<(k==2?50:20+15*k)));
}
int run(){
    prepare();
    for(Mask h=0;h<(1<<20);h++){
        bool ok=true;
        for(auto& t:tests[0])if(popcount(h&t.base)%3==t.bad%3){ok=false;break;}
        if(ok)go(0,h);
    }
    cout << "done\n" << flush;
    return !cout;
}
}

namespace paired {
using Mask = uint64_t;
using Graph = uint32_t;

struct Test {
    Mask triples = 0;
    Graph pairs = 0;
    int size, forbid, bias;
    Mask allow[3][512]{};
};

vector<Test> tests[9];
Mask first, second;

void setup() {
    for (int y = 0; y < 256; ++y) {
        int s = popcount(unsigned(y));
        if (s < 4 || s % 3 == 0) continue;
        int stage = y < 64 ? 6 : y < 128 ? 7 : 8;
        int offset = stage == 6 ? 0 : stage == 7 ? 15 : 21;
        int length = stage == 6 ? 32768 : stage == 7 ? 64 : 128;
        Test t{};
        t.size = s;
        for(unsigned q : {15u,51u,85u,105u,150u,170u,204u,240u})if((y&q)==q)t.bias++;

        int i = 0, j = 0;
        for (unsigned a = 0; a < 256; ++a) {
            bool contained = (a & y) == a;
            if (popcount(a) == 2) t.pairs |= Graph(contained) << i++;
            if (popcount(a) == 3) t.triples |= Mask(contained) << j++;
        }
        for (Graph g = 0; g < Graph(length); ++g) {
            int residue = popcount((g << offset) & t.pairs) % 3;
            for (int r = 0; r < 3; ++r)
                if (r != residue) t.allow[r][g / 64] |= Mask(1) << (g % 64);
        }
        tests[stage].push_back(t);
    }
}

void extend(int stage, Graph prefix) {
    int offset = stage == 6 ? 0 : stage == 7 ? 15 : 21;
    int words = stage == 6 ? 512 : stage == 7 ? 1 : 2;
    Mask candidates[512];
    fill_n(candidates, words, ~Mask(0));
    for (const Test& t : tests[stage]) {
        int r = (t.forbid + 30 - popcount(prefix & t.pairs)) % 3;
        auto allowed = t.allow[r];
        for (int i = 0; i < words; ++i) candidates[i] &= allowed[i];
        if (words == 1 && !candidates[0]) return;
        if (words == 2 && !(candidates[0] | candidates[1])) return;
    }
    for (int i = 0; i < words; ++i)
        for (Mask w = candidates[i]; w; w &= w - 1) {
            Graph g = prefix | (Graph(i * 64 + countr_zero(w)) << offset);
            if (stage < 8) extend(stage + 1, g);
            else cout << first << ' ' << second << ' ' << g << '\n';
        }
}

int run() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    setup();
    int count;
    if (!(cin >> count) || count < 2) return 1;
    vector<vector<Mask>> orbits(count);
    for (auto& row : orbits) {
        int n;
        if (!(cin >> n) || n <= 0) return 1;
        row.resize(n);
        for (Mask& h : row) if (!(cin >> h)) return 1;
    }
    for (int i = 0; i < count; ++i) {
        first = orbits[i].front();
        for (int j = 0; j <= i; ++j)
            for (Mask h : orbits[j]) {
                second = h;
                for (int k = 6; k <= 8; ++k)
                    for (Test& t : tests[k])
                        t.forbid = (t.size + 9 - t.bias + popcount(first & t.triples)
                                    + popcount(second & t.triples)) % 3;
                extend(6, 0);
            }
    }
    cout << "done\n" << flush;
    return !cout;
}
}

int main(int argc, char** argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    if (argc == 2 && string(argv[1]) == "single") return solo::run();
    if (argc == 2 && string(argv[1]) == "pair") return paired::run();
    return 1;
}
