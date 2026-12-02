#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// Rearranges sorted a (size n) and sorted b (size m) so that a holds the n smallest values and b the m largest, both sorted.
void mergeGap(vector<int>& a, vector<int>& b) {
    int n = (int)a.size(), m = (int)b.size(), total = n + m;
    // element idx of the virtual array a + b
    auto at = [&](int idx) -> int& { return idx < n ? a[idx] : b[idx - n]; };
    int gap = (total + 1) / 2;
    while (gap > 0) {
        for (int i = 0, j = gap; j < total; i++, j++)
            // fix every out-of-order pair that is `gap` apart
            if (at(i) > at(j)) swap(at(i), at(j));
        if (gap == 1) break;
        gap = (gap + 1) / 2;  // ceil(gap / 2)
    }
}

int main() {
    vector<pair<vector<int>, vector<int>>> tests = {{{1, 3, 5}, {2, 4, 6}}, {{1, 4, 8, 10}, {2, 3, 9}}, {{}, {1, 2}}, {{1, 2}, {}},
                                                    {{5, 6}, {1, 2}}, {{1, 1}, {1, 1}}, {{-3}, {-5, -1}}, {{}, {}}};
    for (auto [a, b] : tests) {
        string before = "a = " + show(a) + ", b = " + show(b);
        mergeGap(a, b);
        cout << before << " -> a = " << show(a) << ", b = " << show(b) << "\n";
    }
    mt19937 rng(41);  // randomised cross-check against std::sort of the concatenation
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 8), b(rng() % 8);
        for (int& x : a) x = (int)(rng() % 15) - 7;
        for (int& x : b) x = (int)(rng() % 15) - 7;
        sort(a.begin(), a.end());
        sort(b.begin(), b.end());
        vector<int> all = a;
        all.insert(all.end(), b.begin(), b.end());
        sort(all.begin(), all.end());
        mergeGap(a, b);
        vector<int> expectA(all.begin(), all.begin() + a.size()), expectB(all.begin() + a.size(), all.end());
        if (a != expectA || b != expectB) ok = false;
    }
    cout << "random cross-check (2000 pairs): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
