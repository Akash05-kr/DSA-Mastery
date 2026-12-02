#include <bits/stdc++.h>
using namespace std;

// base^n, or cap + 1 as soon as it exceeds cap
long long powerCapped(long long base, int n, long long cap) {
    long long result = 1;
    for (int i = 0; i < n; i++) {
        result *= base;
        // stop early: no overflow (result <= cap * base <= 2^62)
        if (result > cap) return cap + 1;
    }
    return result;
}

int nthRoot(int n, int m) {
    int low = 1, high = m;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        long long val = powerCapped(mid, n, m);  // mid^n, or m + 1 if it exceeds m
        if (val == m) return mid;  // exact root
        else if (val < m) low = mid + 1;  // root (if any) is larger
        else high = mid - 1;  // mid^n is too big
    }
    return -1;  // no integer root
}

int nthRootLinear(int n, int m) {  // reference for the cross-check
    for (int i = 1; i <= m; i++) {
        long long p = powerCapped(i, n, m);
        if (p == m) return i;
        if (p > m) break;
    }
    return -1;
}

int main() {
    vector<pair<int, int>> tests = {{3, 27}, {4, 69}, {2, 16}, {1, 5}, {5, 1}, {31, INT_MAX}, {3, 1000000000}, {2, 46340 * 46340}, {100, 1}, {100, 2}, {2, 2}, {6, 64}};
    for (auto [n, m] : tests) cout << "nthRoot(n = " << n << ", m = " << m << ") -> " << nthRoot(n, m) << "\n";
    mt19937 rng(29);  // randomised cross-check against the linear version
    bool ok = true;
    for (int trial = 0; trial < 4000 && ok; trial++) {
        int n = 1 + rng() % 10, m = 1 + rng() % 5000;
        if (nthRoot(n, m) != nthRootLinear(n, m)) ok = false;
    }
    cout << "random cross-check vs linear search (4000 cases): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
