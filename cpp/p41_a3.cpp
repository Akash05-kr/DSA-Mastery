#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int prefixMap(const vector<int>& a, long long k) {
    map<long long, int> firstIndex;  // prefix sum -> first index where it appears
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        sum += a[i];
        if (sum == k) best = max(best, i + 1);  // subarray a[0..i]
        auto it = firstIndex.find(sum - k);
        if (it != firstIndex.end()) best = max(best, i - it->second);
        // only the FIRST occurrence: it gives the longest subarray
        if (!firstIndex.count(sum)) firstIndex[sum] = i;
    }
    return best;
}

int twoLoops(const vector<int>& a, long long k) {  // reference solution for the cross-check
    int n = (int)a.size(), best = 0;
    for (int i = 0; i < n; i++) {
        long long s = 0;
        for (int j = i; j < n; j++) { s += a[j]; if (s == k) best = max(best, j - i + 1); }
    }
    return best;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{-1, 1, 1}, 1}, {{1, -1, 5, -2, 3}, 3}, {{-2, -1, 2, 1}, 1}, {{}, 0},
        {{0, 0, 0}, 0}, {{1, 2, 3}, 7}, {{10, 5, 2, 7, 1, 9}, 15}, {{3, -3, 3, -3}, 0}};
    for (const auto& [a, k] : tests)
        cout << show(a) << ", k = " << k << " -> " << prefixMap(a, k) << "\n";
    // randomised cross-check against the O(N^2) version (values may be negative)
    mt19937 rng(11);
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 12);
        for (int& x : a) x = (int)(rng() % 11) - 5;
        long long k = (int)(rng() % 15) - 7;
        if (prefixMap(a, k) != twoLoops(a, k)) ok = false;
    }
    cout << "random cross-check (2000 arrays, negatives allowed): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
