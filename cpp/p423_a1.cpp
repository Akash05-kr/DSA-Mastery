#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(const vector<int>& arr, int k, int start, vector<int>& dp) {
        int n = arr.size();
        if (start == n) return 0;
        if (dp[start] != -1) return dp[start];
        int maxSum = 0, maxElem = 0;
        for (int len = 1; len <= k && start + len <= n; len++) {
            maxElem = max(maxElem, arr[start + len - 1]);
            maxSum = max(maxSum, maxElem * len + solve(arr, k, start + len, dp));
        }
        return dp[start] = maxSum;
    }
public:
    int maxSumAfterPartitioning(const vector<int>& arr, int k) {
        vector<int> dp(arr.size(), -1);
        return solve(arr, k, 0, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.maxSumAfterPartitioning({1, 15, 7, 9, 2, 5, 10}, 3) << "\n";
    return 0;
}
