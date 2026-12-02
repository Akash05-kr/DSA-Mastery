#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long countPrefixMap(const vector<int>& a, long long k) {
    // prefix sum -> how many times it occurred so far
    unordered_map<long long, long long> freq;
    freq[0] = 1;  // the empty prefix: lets subarrays starting at index 0 count
    long long prefix = 0, cnt = 0;
    for (int x : a) {
        prefix += x;
        auto it = freq.find(prefix - k);  // earlier prefixes that leave exactly k
        if (it != freq.end()) cnt += it->second;
        freq[prefix]++;  // record AFTER counting (a subarray must be non-empty)
    }
    return cnt;
}

long long countTwoLoops(const vector<int>& a, long long k) {  // reference for the cross-check
    long long cnt = 0;
    for (size_t i = 0; i < a.size(); i++) {
        long long s = 0;
        for (size_t j = i; j < a.size(); j++) { s += a[j]; if (s == k) cnt++; }
    }
    return cnt;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{3, 1, 2, 4}, 6}, {{1, 2, 3}, 3}, {{1, 1, 1}, 2}, {{}, 0}, {{0, 0, 0}, 0},
        {{1, -1, 1, -1}, 0}, {{-1, -1, 1}, 0}, {{5}, 5}, {{1, 2, 3}, 7}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << countPrefixMap(a, k) << "\n";
    mt19937 rng(21);
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 14);
        for (int& x : a) x = (int)(rng() % 7) - 3;
        long long k = (int)(rng() % 9) - 4;
        if (countPrefixMap(a, k) != countTwoLoops(a, k)) ok = false;
    }
    cout << "random cross-check (2000 arrays, negatives allowed): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
