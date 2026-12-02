#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> majorityBoyerMoore(const vector<int>& v) {
    int n = (int)v.size();
    int cnt1 = 0, cnt2 = 0, el1 = 0, el2 = 0;
    for (int x : v) {  // pass 1: find at most two candidates
        if (cnt1 > 0 && x == el1) cnt1++;
        else if (cnt2 > 0 && x == el2) cnt2++;
        else if (cnt1 == 0) { el1 = x; cnt1 = 1; }
        else if (cnt2 == 0) { el2 = x; cnt2 = 1; }
        else { cnt1--; cnt2--; }  // x differs from both: it cancels one vote of each
    }
    cnt1 = cnt2 = 0;  // pass 2: verify the candidates
    for (int x : v) {
        if (x == el1) cnt1++;
        else if (x == el2) cnt2++;
    }
    vector<int> ans;
    if (cnt1 > n / 3) ans.push_back(el1);
    if (cnt2 > n / 3) ans.push_back(el2);
    return ans;
}

// reference for the cross-check (counts with a map)
vector<int> majorityBrute(const vector<int>& v) {
    map<int, int> c;
    for (int x : v) c[x]++;
    vector<int> r;
    for (const auto& e : c) if (e.second > (int)v.size() / 3) r.push_back(e.first);
    return r;
}

int main() {
    vector<vector<int>> tests = {{11, 33, 33, 11, 33, 11}, {1, 2}, {1}, {}, {1, 1, 1, 3, 3, 2, 2, 2}, {1, 2, 3}, {4, 4, 4, 4},
                                 {2, 2, 1, 1, 3, 3}, {3, 3, 4, 2, 4, 4, 2, 4, 4}};
    for (const auto& a : tests) {
        vector<int> r = majorityBoyerMoore(a);
        sort(r.begin(), r.end());  // the problem does not fix an output order: sort for display
        cout << show(a) << " -> " << show(r) << "\n";
    }
    mt19937 rng(17);
    bool ok = true;
    for (int t = 0; t < 5000 && ok; t++) {
        vector<int> a(rng() % 14);
        for (int& x : a) x = rng() % 5;
        vector<int> r = majorityBoyerMoore(a);
        sort(r.begin(), r.end());
        if (r != majorityBrute(a)) ok = false;
    }
    cout << "random cross-check (5000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
