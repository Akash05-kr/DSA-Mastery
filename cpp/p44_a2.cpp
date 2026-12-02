#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int majorityMap(const vector<int>& v) {
    int n = (int)v.size();
    map<int, int> counts;
    for (int x : v) counts[x]++;  // O(log D) per insertion, D = distinct values
    for (const auto& entry : counts)
        if (entry.second > n / 2) return entry.first;
    return -1;
}

int main() {
    vector<vector<int>> tests = {{2, 2, 1, 1, 1, 2, 2}, {3, 2, 3}, {1}, {}, {1, 2, 3}, {1, 1, 2, 2}, {5, 5, 5, 5}, {-4, -4, 2}, {1, 2, 1, 2, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << majorityMap(a) << "\n";
    return 0;
}
