#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int linearSearch(const vector<int>& a, int target) {
    for (int i = 0; i < (int)a.size(); i++)
        if (a[i] == target) return i;
    return -1;
}

int main() {
    vector<int> base = {3, 4, 6, 7, 9, 12, 16, 17};
    vector<pair<vector<int>, int>> tests = {{base, 6}, {base, 17}, {base, 3}, {base, 5}, {base, 100}, {base, -5}, {{}, 4}, {{5}, 5}, {{5}, 4}};
    for (const auto& [a, t] : tests) cout << show(a) << ", target " << t << " -> " << linearSearch(a, t) << "\n";
    return 0;
}
