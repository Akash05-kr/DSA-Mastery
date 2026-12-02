#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int knapsackUtil(const vector<int>& wt, const vector<int>& val, int ind, int W, vector<vector<int>>& dp) {
        if (ind == 0) return (W / wt[0]) * val[0];
        if (dp[ind][W] != -1) return dp[ind][W];
        int notTaken = knapsackUtil(wt, val, ind - 1, W, dp);
        int taken = (wt[ind] <= W) ? val[ind] + knapsackUtil(wt, val, ind, W - wt[ind], dp) : INT_MIN;
        return dp[ind][W] = max(notTaken, taken);
    }

    int unboundedKnapsack(int n, int W, const vector<int>& val, const vector<int>& wt) {
        vector<vector<int>> dp(n, vector<int>(W + 1, -1));
        return knapsackUtil(wt, val, n - 1, W, dp);
    }
};

int main() {
    vector<int> wt = {2, 4, 6}, val = {5, 11, 13};
    Solution obj;
    cout << obj.unboundedKnapsack(wt.size(), 10, val, wt) << "\n";
    return 0;
}
