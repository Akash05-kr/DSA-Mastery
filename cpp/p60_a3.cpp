#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long countXorPrefixMap(const vector<int>& a, int k) {
    unordered_map<int, long long> freq;  // prefix XOR -> how many times seen
    freq[0] = 1;  // the empty prefix
    int xr = 0;
    long long cnt = 0;
    for (int x : a) {
        xr ^= x;  // prefix XOR up to this element
        auto it = freq.find(xr ^ k);  // earlier prefixes that leave exactly k
        if (it != freq.end()) cnt += it->second;
        freq[xr]++;  // record AFTER counting
    }
    return cnt;
}

long long countXorTwoLoops(const vector<int>& a, int k) {  // reference for the cross-check
    long long cnt = 0;
    for (size_t i = 0; i < a.size(); i++) {
        int xorr = 0;
        for (size_t j = i; j < a.size(); j++) { xorr ^= a[j]; if (xorr == k) cnt++; }
    }
    return cnt;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{4, 2, 2, 6, 4}, 6}, {{5, 6, 7, 8, 9}, 5}, {{}, 0}, {{0, 0, 0}, 0}, {{1, 2, 3}, 0},
        {{5}, 5}, {{1, 1, 1, 1}, 0}, {{3, 3, 3}, 3}, {{7, 0, 7}, 7}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << countXorPrefixMap(a, k) << "\n";
    mt19937 rng(31);
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 14);
        for (int& x : a) x = rng() % 8;
        int k = rng() % 8;
        if (countXorPrefixMap(a, k) != countXorTwoLoops(a, k)) ok = false;
    }
    cout << "random cross-check (2000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
