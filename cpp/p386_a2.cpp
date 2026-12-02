#include <bits/stdc++.h>
using namespace std;

int minSubsetSumDifference(const vector<int>& arr, int n) {
    int totSum = accumulate(arr.begin(), arr.end(), 0);
    vector<vector<bool>> dp(n, vector<bool>(totSum + 1, false));
    for (int i = 0; i < n; i++) dp[i][0] = true;
    if (arr[0] <= totSum) dp[0][arr[0]] = true;
    for (int i = 1; i < n; i++) {
        for (int s = 1; s <= totSum; s++) {
            bool notTaken = dp[i - 1][s];
            bool taken = (arr[i] <= s) ? dp[i - 1][s - arr[i]] : false;
            dp[i][s] = notTaken || taken;
        }
    }
    int mini = INT_MAX;
    for (int s = 0; s <= totSum / 2; s++) {
        if (dp[n - 1][s]) mini = min(mini, totSum - 2 * s);
    }
    return mini;
}

int main() {
    vector<int> arr = {1, 2, 3, 4};
    cout << minSubsetSumDifference(arr, arr.size()) << "\n";
    return 0;
}
