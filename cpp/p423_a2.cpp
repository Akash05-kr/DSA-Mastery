#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxSumAfterPartitioning(const vector<int>& arr, int k) {
        int n = arr.size();
        vector<int> dp(n + 1, 0);
        for (int i = n - 1; i >= 0; i--) {
            int maxElem = 0, maxSum = 0;
            for (int len = 1; len <= k && i + len <= n; len++) {
                maxElem = max(maxElem, arr[i + len - 1]);
                maxSum = max(maxSum, maxElem * len + dp[i + len]);
            }
            dp[i] = maxSum;
        }
        return dp[0];
    }
};

int main() {
    Solution sol;
    cout << sol.maxSumAfterPartitioning({1, 15, 7, 9, 2, 5, 10}, 3) << "\n";
    return 0;
}
