#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> repMissBrute(const vector<int>& a) {
    int n = (int)a.size(), repeating = -1, missing = -1;
    for (int i = 1; i <= n; i++) {
        int cnt = 0;
        for (int x : a) if (x == i) cnt++;  // occurrences of i
        if (cnt == 2) repeating = i;
        else if (cnt == 0) missing = i;
        if (repeating != -1 && missing != -1) break;
    }
    return {repeating, missing};
}

int main() {
    vector<vector<int>> tests = {{3, 1, 2, 5, 4, 6, 7, 5}, {1, 1}, {2, 2}, {1, 2, 2, 4}, {4, 3, 6, 2, 1, 1}, {5, 3, 1, 4, 4}, {2, 3, 3, 1}};
    for (const auto& a : tests) {
        auto [rep, miss] = repMissBrute(a);
        cout << show(a) << " -> repeating " << rep << ", missing " << miss << "\n";
    }
    return 0;
}
