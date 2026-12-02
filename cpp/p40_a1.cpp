#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int threeLoops(const vector<int>& a, long long k) {
    int n = (int)a.size(), best = 0;
    for (int i = 0; i < n; i++)
        for (int j = i; j < n; j++) {
            long long s = 0;
            for (int t = i; t <= j; t++) s += a[t];  // recompute the sum from scratch
            if (s == k) best = max(best, j - i + 1);
        }
    return best;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{2, 3, 5, 1, 9}, 10}, {{1, 2, 3, 1, 1, 1, 1, 3, 3, 3}, 6}, {{}, 5},
        {{5}, 5}, {{5}, 3}, {{1, 2, 1}, 3}, {{1, 1, 1, 1}, 2}, {{0, 0, 1}, 1}};
    for (const auto& [a, k] : tests)
        cout << show(a) << ", k = " << k << " -> " << threeLoops(a, k) << "\n";
    return 0;
}
