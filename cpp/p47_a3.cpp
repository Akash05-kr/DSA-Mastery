#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> rearrangeAnyCounts(const vector<int>& a) {
    vector<int> pos, neg;
    for (int x : a) { if (x > 0) pos.push_back(x); else neg.push_back(x); }
    vector<int> result;
    result.reserve(a.size());
    size_t common = min(pos.size(), neg.size());
    for (size_t i = 0; i < common; i++) {  // alternate while both lists have elements
        result.push_back(pos[i]);
        result.push_back(neg[i]);
    }
    // leftovers (at most one loop runs)
    for (size_t i = common; i < pos.size(); i++) result.push_back(pos[i]);
    for (size_t i = common; i < neg.size(); i++) result.push_back(neg[i]);
    return result;
}

int main() {
    vector<vector<int>> tests = {{1, 2, -4, -5}, {3, 1, -2, -5, 2, -4}, {0, -1, 2, 3}, {}, {5, -5}, {-1, -2, 3, 4}, {1, 2, -4, -5, 3, 4}, {-1, -2, -3, 1}, {1, 2, 3}, {-1, -2}, {0, 0, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << show(rearrangeAnyCounts(a)) << "\n";
    return 0;
}
