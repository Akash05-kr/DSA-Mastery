#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int singleMap(const vector<int>& a) {
    map<int, int> counts;
    for (int x : a) counts[x]++;  // O(log M) per insertion, M = number of distinct values
    for (const auto& entry : counts)
        if (entry.second == 1) return entry.first;
    return -1;
}

int main() {
    vector<vector<int>> tests = {{4, 1, 2, 1, 2}, {7}, {2, 2, 1}, {0, 3, 0}, {1, 1, 2, 3, 3}, {-3, 5, -3}, {-1, -1, -2}};
    for (const auto& a : tests) cout << show(a) << " -> " << singleMap(a) << "\n";
    return 0;
}
