#include <bits/stdc++.h>
using namespace std;

class Solution {
    static constexpr long long M1 = 1000000007LL;
    static constexpr long long M2 = 1000000009LL;
    static constexpr long long B = 31LL;

    uint64_t packHash(const string& s) {
        long long h1 = 0, h2 = 0;
        for (char ch : s) {
            int val = ch - 'a' + 1;
            h1 = (h1 * B + val) % M1;
            h2 = (h2 * B + val) % M2;
        }
        return (static_cast<uint64_t>(h1) << 32) | static_cast<uint64_t>(h2);
    }

public:
    string completeString(vector<string>& nums) {
        unordered_set<uint64_t> seen;
        seen.reserve(nums.size() * 2);
        for (const string& w : nums) seen.insert(packHash(w));

        string ans = "";
        for (const string& w : nums) {
            long long h1 = 0, h2 = 0;
            bool ok = true;
            for (char ch : w) {
                int val = ch - 'a' + 1;
                h1 = (h1 * B + val) % M1;
                h2 = (h2 * B + val) % M2;
                uint64_t key = (static_cast<uint64_t>(h1) << 32) | static_cast<uint64_t>(h2);
                if (!seen.count(key)) {
                    ok = false;
                    break;
                }
            }
            if (ok && (w.size() > ans.size() || (w.size() == ans.size() && w < ans))) {
                ans = w;
            }
        }
        return ans.empty() ? "None" : ans;
    }
};

int main() {
    vector<string> nums = {"n", "ni", "nin", "ninj", "ninja", "ninga"};
    Solution sol;
    cout << sol.completeString(nums) << "\n";
    return 0;
}
