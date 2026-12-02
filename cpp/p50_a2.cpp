#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int longestSort(vector<int> a) {  // by value: the caller's array keeps its order
    if (a.empty()) return 0;
    sort(a.begin(), a.end());
    int longest = 1, curr = 1;
    for (size_t i = 1; i < a.size(); i++) {
        if (a[i] == a[i - 1]) continue;  // duplicates do not change the run
        if ((long long)a[i] == (long long)a[i - 1] + 1) curr++;  // consecutive value
        else { longest = max(longest, curr); curr = 1; }  // gap: start a new run
    }
    return max(longest, curr);
}

int main() {
    vector<vector<int>> tests = {{100, 200, 1, 2, 3, 4}, {}, {5}, {1, 2, 2, 3}, {9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6}, {10, 5, 12},
                                 {INT_MAX, INT_MAX - 1, INT_MIN}, {1, 2, 0, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << longestSort(a) << "\n";
    return 0;
}
