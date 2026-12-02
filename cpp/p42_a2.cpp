#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> twoSumIndicesHash(const vector<int>& a, int target) {
    unordered_map<long long, int> seen;  // value -> index of its latest occurrence
    for (int i = 0; i < (int)a.size(); i++) {
        long long need = (long long)target - a[i];  // long long: target - a[i] can overflow int
        auto it = seen.find(need);
        if (it != seen.end()) return {it->second, i};  // the partner appeared earlier
        seen[a[i]] = i;  // insert AFTER the lookup so an element never pairs with itself
    }
    return {-1, -1};
}
bool twoSumExistsHash(const vector<int>& a, int target) { return twoSumIndicesHash(a, target).first != -1; }

int main() {
    vector<pair<vector<int>, int>> tests = {{{2, 6, 5, 8, 11}, 14}, {{2, 6, 5, 8, 11}, 100}, {{3, 3}, 6}, {{1}, 2}, {{}, 0}, {{-3, 4, 3, 90}, 0},
        {{5, 1, 5}, 10}, {{-2000000000, 7}, 2000000000}, {{-2000000000, -2000000000, 294967296}, 294967296},
        {{1500000000, 600000000, 1}, 2100000000}};
    for (const auto& [a, t] : tests) {
        pair<int, int> idx = twoSumIndicesHash(a, t);
        bool exists = twoSumExistsHash(a, t);
        cout << show(a) << " target " << t << " -> " << (exists ? "yes" : "no") << ", indices [" << idx.first << ", " << idx.second << "]"
             << (exists == (idx.first != -1) ? "" : "  MISMATCH") << "\n";
    }
    return 0;
}
