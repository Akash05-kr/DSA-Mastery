#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int longestHash(const vector<int>& a) {
    // long long keys: v - 1 and x + 1 cannot overflow
    unordered_set<long long> st(a.begin(), a.end());
    int longest = 0;
    for (long long v : st) {
        if (st.count(v - 1)) continue;  // v is in the middle of a run: skip
        int cnt = 1;
        long long x = v;  // v starts a run: walk upwards
        while (st.count(x + 1)) { x++; cnt++; }
        longest = max(longest, cnt);
    }
    return longest;  // 0 for an empty set
}

int main() {
    vector<vector<int>> tests = {{100, 200, 1, 2, 3, 4}, {}, {5}, {1, 2, 2, 3}, {9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6}, {10, 5, 12},
                                 {INT_MAX, INT_MAX - 1, INT_MIN}, {1, 2, 0, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << longestHash(a) << "\n";
    return 0;
}
