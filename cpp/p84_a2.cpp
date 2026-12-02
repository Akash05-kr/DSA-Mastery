#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
long long ceilSum(const vector<int>& a, int d) {
    long long sum = 0;
    for (int x : a) sum += ((long long)x + d - 1) / d;  // integer ceil(x / d), 64-bit
    return sum;
}

int smallestDivisor(const vector<int>& a, long long limit) {  // a non-empty
    if ((long long)a.size() > limit) return -1;  // impossible: the sum is at least n
    int low = 1, high = *max_element(a.begin(), a.end());
    int ans = high;  // d = max(a) turns every term into 1, so it always works
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (ceilSum(a, mid) <= limit) {
            ans = mid;  // valid: try a smaller divisor
            high = mid - 1;
        } else {
            low = mid + 1;  // sum too large: need a bigger divisor
        }
    }
    return ans;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{1, 2, 3, 4, 5}, 8}, {{44, 22, 33, 11, 1}, 5}, {{21212, 10101, 12121}, 1000000}, {{1, 2, 5, 9}, 6},
        {{5}, 1}, {{1, 1, 1}, 2}, {{1000000000, 1000000000, 1000000000}, 3}};
    for (const auto& [a, limit] : tests) cout << show(a) << ", limit = " << limit << " -> " << smallestDivisor(a, limit) << "\n";
    // 100000 x 1e9 with limit 2e9: int sums would overflow
    vector<int> big(100000, 1000000000);
    cout << "100000 x 1000000000, limit = 2000000000 -> " << smallestDivisor(big, 2000000000LL) << "\n";
    mt19937 rng(35);  // randomised cross-check against the linear search
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> a(1 + rng() % 7);
        for (int& x : a) x = 1 + rng() % 40;
        long long limit = a.size() + rng() % 40;
        int expected = -1;
        if ((long long)a.size() <= limit) { expected = *max_element(a.begin(), a.end()); for (int d = 1; d <= expected; d++) if (ceilSum(a, d) <= limit) { expected = d; break; } }
        if (smallestDivisor(a, limit) != expected) ok = false;
    }
    cout << "random cross-check vs linear search (3000 cases): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
