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

long long iterations = 0;

int nthRootLinear(int n, int m) {
    for (int i = 1; i <= m; i++) {
        iterations++;
        long long p = powerCapped(i, n, m);
        if (p == m) return i;
        if (p > m) break;  // powers only grow with i: no larger i can work
    }
    return -1;
}

int main() {
    vector<pair<int, int>> tests = {{3, 27}, {4, 69}, {2, 16}, {1, 5}, {5, 1}, {31, INT_MAX}, {3, 1000000000}, {2, 46340 * 46340}, {100, 1}, {100, 2}, {2, 2}, {6, 64}};
    for (auto [n, m] : tests) cout << "nthRoot(n = " << n << ", m = " << m << ") -> " << nthRootLinear(n, m) << "\n";
    iterations = 0;
    nthRootLinear(100, 1000000);
    cout << "corrected brute iterations for n = 100, m = 1000000: " << iterations << "\n";
    return 0;
}
