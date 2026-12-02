#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long maxProductPrefixSuffix(const vector<int>& a) {  // a must be non-empty
    int n = (int)a.size();
    long long pre = 1, suf = 1, ans = LLONG_MIN;
    for (int i = 0; i < n; i++) {
        if (pre == 0) pre = 1;  // a zero ends a block: start a fresh product
        if (suf == 0) suf = 1;
        pre *= a[i];  // product of the prefix block ending at i
        suf *= a[n - 1 - i];  // product of the suffix block starting at n-1-i
        ans = max(ans, max(pre, suf));
    }
    return ans;
}

long long maxProductBrute(const vector<int>& nums) {  // nums must be non-empty
    long long best = nums[0];
    for (size_t i = 0; i < nums.size(); i++) {
        long long prod = 1;
        for (size_t j = i; j < nums.size(); j++) {
            prod *= nums[j];  // carry the product forward instead of recomputing
            best = max(best, prod);
        }
    }
    return best;
}

int main() {
    vector<vector<int>> tests = {{2, 3, -2, 4}, {-2, 0, -1}, {0, -2, -3, 0, -2, -4}, {-2}, {-2, 3, -4}, {0}, {-3, -1, -1}, {1, -2, -3, 4}};
    for (const auto& a : tests) cout << show(a) << " -> " << maxProductPrefixSuffix(a) << "\n";
    vector<int> twos(31, 2);  // 2^31 does not fit in int
    cout << "[2 x 31] -> " << maxProductPrefixSuffix(twos) << "\n";
    mt19937 rng(71);
    bool ok = true;
    for (int t = 0; t < 3000 && ok; t++) {
        vector<int> a(1 + rng() % 10);
        for (int& x : a) x = (int)(rng() % 7) - 3;
        if (maxProductPrefixSuffix(a) != maxProductBrute(a)) ok = false;
    }
    cout << "random cross-check (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
