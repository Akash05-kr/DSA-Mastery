#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// by value: the caller's array keeps its order
bool twoSumExistsTwoPointer(vector<int> a, int target) {
    sort(a.begin(), a.end());
    int left = 0, right = (int)a.size() - 1;
    while (left < right) {
        long long sum = (long long)a[left] + a[right];
        if (sum == target) return true;
        else if (sum < target) left++;  // need a larger sum
        else right--;  // need a smaller sum
    }
    return false;
}

// sort (value, index) pairs to keep the indices
pair<int, int> twoSumIndicesTwoPointer(const vector<int>& a, int target) {
    vector<pair<int, int>> v;
    for (int i = 0; i < (int)a.size(); i++) v.push_back({a[i], i});
    sort(v.begin(), v.end());
    int left = 0, right = (int)v.size() - 1;
    while (left < right) {
        long long sum = (long long)v[left].first + v[right].first;
        if (sum == target) return {min(v[left].second, v[right].second), max(v[left].second, v[right].second)};
        else if (sum < target) left++;
        else right--;
    }
    return {-1, -1};
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{2, 6, 5, 8, 11}, 14}, {{2, 6, 5, 8, 11}, 100}, {{3, 3}, 6}, {{1}, 2}, {{}, 0}, {{-3, 4, 3, 90}, 0},
        {{5, 1, 5}, 10}, {{-2000000000, 7}, 2000000000}, {{-2000000000, -2000000000, 294967296}, 294967296},
        {{1500000000, 600000000, 1}, 2100000000}};
    for (const auto& [a, t] : tests) {
        pair<int, int> idx = twoSumIndicesTwoPointer(a, t);
        bool exists = twoSumExistsTwoPointer(a, t);
        cout << show(a) << " target " << t << " -> " << (exists ? "yes" : "no") << ", indices [" << idx.first << ", " << idx.second << "]"
             << (exists == (idx.first != -1) ? "" : "  MISMATCH") << "\n";
    }
    return 0;
}
