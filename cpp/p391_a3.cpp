#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findTargetSumWays(const vector<int>& nums, int target) {
        int total = accumulate(nums.begin(), nums.end(), 0);
        if (abs(target) > total || (total + target) % 2 != 0) return 0;
        int newTarget = (total + target) / 2;
        vector<int> dp(newTarget + 1, 0);
        dp[0] = 1;
        for (int num : nums) {
            for (int j = newTarget; j >= num; j--) dp[j] += dp[j - num];
        }
        return dp[newTarget];
    }
};

int main() {
    Solution sol;
    cout << sol.findTargetSumWays({1, 1, 1, 1, 1}, 3) << "\n";
    return 0;
}
