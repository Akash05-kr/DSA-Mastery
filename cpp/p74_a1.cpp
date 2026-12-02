#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int searchLinear(const vector<int>& a, int k) {
    for (int i = 0; i < (int)a.size(); i++)
        if (a[i] == k) return i;
    return -1;
}

int main() {
    vector<int> r = {7, 8, 9, 1, 2, 3, 4, 5, 6};
    vector<pair<vector<int>, int>> tests = {{r, 1}, {r, 7}, {r, 6}, {r, 10}, {{4, 5, 6, 7, 0, 1, 2}, 0}, {{1}, 1}, {{1}, 0}, {{}, 5},
                                            {{3, 1}, 1}, {{5, 1, 3}, 3}, {{1, 2, 3, 4, 5}, 4}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << searchLinear(a, k) << "\n";
    return 0;
}
