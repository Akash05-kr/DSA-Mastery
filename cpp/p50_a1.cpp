#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

bool contains(const vector<int>& a, long long value) {  // linear search
    for (int x : a) if (x == value) return true;
    return false;
}

int longestBrute(const vector<int>& a) {
    if (a.empty()) return 0;  // the source returns 1 for an empty array
    int longest = 1;
    for (int start : a) {
        long long x = start;  // long long: x + 1 must not overflow
        int cnt = 1;
        while (contains(a, x + 1)) { x++; cnt++; }  // follow the chain upwards
        longest = max(longest, cnt);
    }
    return longest;
}

int main() {
    vector<vector<int>> tests = {{100, 200, 1, 2, 3, 4}, {}, {5}, {1, 2, 2, 3}, {9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6}, {10, 5, 12},
                                 {INT_MAX, INT_MAX - 1, INT_MIN}, {1, 2, 0, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << longestBrute(a) << "\n";
    return 0;
}
