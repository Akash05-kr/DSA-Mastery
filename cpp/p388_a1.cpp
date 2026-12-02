#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countPartitions(const vector<int>& arr, int d) {
        int totalSum = accumulate(arr.begin(), arr.end(), 0);
        if (d < 0 || d > totalSum || (totalSum + d) % 2 != 0) return 0;
        int target = (totalSum + d) / 2;
        int n = arr.size();
        vector<int> dp(target + 1, 0);
        dp[0] = 1;
        if (arr[0] <= target) dp[arr[0]] += 1;
        for (int i = 1; i < n; i++) {
            vector<int> curr(target + 1, 0);
            for (int sum = 0; sum <= target; sum++) {
                int notTake = dp[sum];
                int take = (arr[i] <= sum) ? dp[sum - arr[i]] : 0;
                curr[sum] = take + notTake;
            }
            dp = curr;
        }
        return dp[target];
    }
};

int main() {
    Solution sol;
    vector<int> arr = {1, 1, 2, 3};
    cout << sol.countPartitions(arr, 1) << "\n";
    return 0;
}
