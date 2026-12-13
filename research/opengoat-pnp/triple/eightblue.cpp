// Exhaustive two-red compatibility for eightblue.py. C++20.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Mask = uint64_t;
using Graph = uint32_t;

struct Test {
    Mask triples = 0;
    Graph pairs = 0;
    int size, forbid;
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

int main() {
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
    for (int i = 1; i < count; ++i) {
        first = orbits[i].front();
        for (int j = 0; j <= i; ++j)
            for (Mask h : orbits[j]) {
                second = h;
                for (int k = 6; k <= 8; ++k)
                    for (Test& t : tests[k])
                        t.forbid = (t.size + popcount(first & t.triples)
                                    + popcount(second & t.triples)) % 3;
                extend(6, 0);
            }
    }
    cout << "done\n" << flush;
    return !cout;
}
