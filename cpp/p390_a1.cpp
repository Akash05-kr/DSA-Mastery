#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(const vector<int>& coins, int rem, vector<int>& dp) {
        if (rem == 0) return 0;
        if (rem < 0) return -1;
        if (dp[rem] != -2) return dp[rem];
        int mini = INT_MAX;
        for (int coin : coins) {
            int res = solve(coins, rem - coin, dp);
            if (res >= 0) mini = min(mini, 1 + res);
        }
        return dp[rem] = (mini == INT_MAX) ? -1 : mini;
    }
public:
    int coinChange(const vector<int>& coins, int amount) {
        vector<int> dp(amount + 1, -2);
        return solve(coins, amount, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.coinChange({1, 2, 5}, 11) << "\n";
    return 0;
}
