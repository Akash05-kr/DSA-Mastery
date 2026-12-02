#include <bits/stdc++.h>
using namespace std;

bool canPartition(int n, const vector<int>& arr) {
    int totalSum = accumulate(arr.begin(), arr.end(), 0);
    if (totalSum % 2 != 0) return false;
    int target = totalSum / 2;
    vector<vector<bool>> dp(n, vector<bool>(target + 1, false));
    for (int i = 0; i < n; i++) dp[i][0] = true;
    if (arr[0] <= target) dp[0][arr[0]] = true;
    for (int i = 1; i < n; i++) {
        for (int t = 1; t <= target; t++) {
            bool notTaken = dp[i - 1][t];
            bool taken = (arr[i] <= t) ? dp[i - 1][t - arr[i]] : false;
            dp[i][t] = notTaken || taken;
        }
    }
    return dp[n - 1][target];
}

int main() {
    vector<int> arr = {2, 3, 3, 3, 4, 5};
    cout << canPartition(arr.size(), arr) << "\n";
    return 0;
}
