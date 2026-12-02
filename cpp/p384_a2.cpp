#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool subsetSumToK(int n, int k, const vector<int>& arr) {
        vector<vector<bool>> dp(n, vector<bool>(k + 1, false));
        for (int i = 0; i < n; i++) dp[i][0] = true;
        if (arr[0] <= k) dp[0][arr[0]] = true;
        for (int i = 1; i < n; i++) {
            for (int target = 1; target <= k; target++) {
                bool notTaken = dp[i - 1][target];
                bool taken = (arr[i] <= target) ? dp[i - 1][target - arr[i]] : false;
                dp[i][target] = notTaken || taken;
            }
        }
        return dp[n - 1][k];
    }
};

int main() {
    vector<int> arr = {1, 2, 3, 4};
    Solution sol;
    cout << sol.subsetSumToK(arr.size(), 4, arr) << "\n";
    return 0;
}
