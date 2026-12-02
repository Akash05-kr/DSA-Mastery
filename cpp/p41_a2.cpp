#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int twoLoops(const vector<int>& a, long long k) {
    int n = (int)a.size(), best = 0;
    for (int i = 0; i < n; i++) {
        long long s = 0;
        for (int j = i; j < n; j++) {
            s += a[j];
            if (s == k) best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{-1, 1, 1}, 1}, {{1, -1, 5, -2, 3}, 3}, {{-2, -1, 2, 1}, 1}, {{}, 0},
        {{0, 0, 0}, 0}, {{1, 2, 3}, 7}, {{10, 5, 2, 7, 1, 9}, 15}, {{3, -3, 3, -3}, 0}};
    for (const auto& [a, k] : tests)
        cout << show(a) << ", k = " << k << " -> " << twoLoops(a, k) << "\n";
    return 0;
}
