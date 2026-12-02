#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> longestIncreasingSubsequence(const vector<int>& nums) {
        int n = nums.size();
        if (n == 0) return {};
        vector<int> dp(n, 1), prev(n, -1);
        for (int i = 1; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i] && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1;
                    prev[i] = j;
                }
            }
        }
        int maxLen = 0, lastIndex = 0;
        for (int i = 0; i < n; i++) {
            if (dp[i] > maxLen) {
                maxLen = dp[i];
                lastIndex = i;
            }
        }
        vector<int> lis;
        while (lastIndex != -1) {
            lis.push_back(nums[lastIndex]);
            lastIndex = prev[lastIndex];
        }
        reverse(lis.begin(), lis.end());
        return lis;
    }
};

int main() {
    Solution sol;
    vector<int> lis = sol.longestIncreasingSubsequence({10, 22, 9, 33, 21, 50, 41, 60, 80});
    for (size_t i = 0; i < lis.size(); i++) cout << (i ? " " : "") << lis[i];
    cout << "\n";
    return 0;
}
