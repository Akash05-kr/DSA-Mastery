#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

bool searchLinear(const vector<int>& arr, int k) {
    for (int x : arr)
        if (x == k) return true;
    return false;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{7, 8, 1, 2, 3, 3, 3, 4, 5, 6}, 3}, {{2, 5, 6, 0, 0, 1, 2}, 0}, {{2, 5, 6, 0, 0, 1, 2}, 3}, {{1, 0, 1, 1, 1}, 0},
        {{3, 3, 3, 3, 3}, 3}, {{3, 3, 3, 3, 3}, 5}, {{}, 1}, {{1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1}, 2}, {{1, 1, 1, 1, 2, 1, 1, 1, 1, 1}, 2}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << (searchLinear(a, k) ? "true" : "false") << "\n";
    return 0;
}
