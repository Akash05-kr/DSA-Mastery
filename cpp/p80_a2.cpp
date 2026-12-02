#include <bits/stdc++.h>
using namespace std;


int floorSqrt(int n) {
    if (n < 2) return n;  // sqrt(0) = 0, sqrt(1) = 1
    int left = 1, right = n / 2, ans = 0;  // for n >= 2 the root is at most n / 2
    while (left <= right) {
        long long mid = left + (right - left) / 2;
        if (mid * mid <= n) {  // 64-bit square: no overflow
            ans = (int)mid;  // mid is a valid root ...
            left = (int)mid + 1;  // ... look for a larger one
        } else {
            right = (int)mid - 1;  // mid is too big
        }
    }
    return ans;
}

int main() {
    vector<int> tests = {0, 1, 2, 3, 4, 8, 9, 15, 16, 28, 36, INT_MAX, 1000000000, 46340 * 46340};
    for (int n : tests) cout << "sqrt(" << n << ") -> " << floorSqrt(n) << "\n";
    mt19937 rng(27);  // randomised cross-check against sqrtl
    bool ok = true;
    for (int trial = 0; trial < 5000 && ok; trial++) {
        int n = (int)(rng() % 2147483648u);
        long long expected = (long long)sqrtl((long double)n);
        // fix possible rounding of the floating-point reference
        while (expected * expected > n) expected--;
        while ((expected + 1) * (expected + 1) <= n) expected++;
        if (floorSqrt(n) != expected) ok = false;
    }
    cout << "random cross-check vs sqrtl (5000 values): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
