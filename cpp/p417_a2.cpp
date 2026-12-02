#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(const vector<int>& arr, int i, int j, vector<vector<int>>& dp) {
        if (i == j) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int minCost = INT_MAX;
        for (int k = i; k < j; k++) {
            int total = solve(arr, i, k, dp) + solve(arr, k + 1, j, dp) + arr[i - 1] * arr[k] * arr[j];
            minCost = min(minCost, total);
        }
        return dp[i][j] = minCost;
    }
public:
    int matrixChainOrder(const vector<int>& arr) {
        int n = arr.size();
        vector<vector<int>> dp(n, vector<int>(n, -1));
        return solve(arr, 1, n - 1, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.matrixChainOrder({40, 20, 30, 10, 30}) << "\n";
    return 0;
}
