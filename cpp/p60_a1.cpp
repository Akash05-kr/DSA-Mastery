#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long countXorThreeLoops(const vector<int>& a, int k) {
    int n = (int)a.size();
    long long cnt = 0;
    for (int i = 0; i < n; i++)
        for (int j = i; j < n; j++) {
            int xorr = 0;
            for (int t = i; t <= j; t++) xorr ^= a[t];  // recompute the XOR of a[i..j]
            if (xorr == k) cnt++;
        }
    return cnt;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{4, 2, 2, 6, 4}, 6}, {{5, 6, 7, 8, 9}, 5}, {{}, 0}, {{0, 0, 0}, 0}, {{1, 2, 3}, 0},
        {{5}, 5}, {{1, 1, 1, 1}, 0}, {{3, 3, 3}, 3}, {{7, 0, 7}, 7}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << countXorThreeLoops(a, k) << "\n";
    return 0;
}
