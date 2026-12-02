#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// requires equally many positives and non-positives
vector<int> rearrangeBuckets(const vector<int>& a) {
    vector<int> pos, neg;
    for (int x : a) {
        if (x > 0) pos.push_back(x);  // 0 counts as "negative" here (one rule everywhere)
        else       neg.push_back(x);
    }
    vector<int> result(a.size());
    for (size_t i = 0; i < pos.size(); i++) {
        result[2 * i]     = pos[i];  // positives on even indices
        result[2 * i + 1] = neg[i];  // negatives on odd indices
    }
    return result;
}

int main() {
    vector<vector<int>> tests = {{1, 2, -4, -5}, {3, 1, -2, -5, 2, -4}, {0, -1, 2, 3}, {}, {5, -5}, {-1, -2, 3, 4}};
    for (const auto& a : tests) cout << show(a) << " -> " << show(rearrangeBuckets(a)) << "\n";
    return 0;
}
