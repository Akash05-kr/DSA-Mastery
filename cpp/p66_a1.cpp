#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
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
    for (const auto& a : tests) cout << show(a) << " -> " << maxProductBrute(a) << "\n";
    vector<int> twos(31, 2);  // 2^31 does not fit in int
    cout << "[2 x 31] -> " << maxProductBrute(twos) << "\n";
    return 0;
}
