#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> twoSumIndicesBrute(const vector<int>& a, int target) {
    int n = (int)a.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            // long long: the int sum may overflow
            if ((long long)a[i] + a[j] == target) return {i, j};
    return {-1, -1};
}
bool twoSumExistsBrute(const vector<int>& a, int target) { return twoSumIndicesBrute(a, target).first != -1; }

int main() {
    vector<pair<vector<int>, int>> tests = {{{2, 6, 5, 8, 11}, 14}, {{2, 6, 5, 8, 11}, 100}, {{3, 3}, 6}, {{1}, 2}, {{}, 0}, {{-3, 4, 3, 90}, 0},
        {{5, 1, 5}, 10}, {{-2000000000, 7}, 2000000000}, {{-2000000000, -2000000000, 294967296}, 294967296},
        {{1500000000, 600000000, 1}, 2100000000}};
    for (const auto& [a, t] : tests) {
        pair<int, int> idx = twoSumIndicesBrute(a, t);
        bool exists = twoSumExistsBrute(a, t);
        cout << show(a) << " target " << t << " -> " << (exists ? "yes" : "no") << ", indices [" << idx.first << ", " << idx.second << "]"
             << (exists == (idx.first != -1) ? "" : "  MISMATCH") << "\n";
    }
    return 0;
}
