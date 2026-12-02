#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long maxProductDP(const vector<int>& nums) {  // nums must be non-empty
    long long res = nums[0], maxProd = nums[0], minProd = nums[0];
    for (size_t i = 1; i < nums.size(); i++) {
        long long cur = nums[i];
        // a negative factor turns the smallest product into the largest
        if (cur < 0) swap(maxProd, minProd);
        // extend the previous subarray or start fresh at cur
        maxProd = max(cur, maxProd * cur);
        minProd = min(cur, minProd * cur);
        res = max(res, maxProd);
    }
    return res;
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
    for (const auto& a : tests) cout << show(a) << " -> " << maxProductDP(a) << "\n";
    vector<int> twos(31, 2);  // 2^31 does not fit in int
    cout << "[2 x 31] -> " << maxProductDP(twos) << "\n";
    mt19937 rng(71);
    bool ok = true;
    for (int t = 0; t < 3000 && ok; t++) {
        vector<int> a(1 + rng() % 10);
        for (int& x : a) x = (int)(rng() % 7) - 3;
        if (maxProductDP(a) != maxProductBrute(a)) ok = false;
    }
    cout << "random cross-check (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
