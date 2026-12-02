#include <bits/stdc++.h>
using namespace std;

bool subsetSumUtil(int ind, int target, const vector<int>& arr, vector<vector<int>>& dp) {
    if (target == 0) return true;
    if (ind == 0) return arr[0] == target;
    if (dp[ind][target] != -1) return dp[ind][target];
    bool notTaken = subsetSumUtil(ind - 1, target, arr, dp);
    bool taken = (arr[ind] <= target) ? subsetSumUtil(ind - 1, target - arr[ind], arr, dp) : false;
    dp[ind][target] = (notTaken || taken);
    return dp[ind][target];
}

int minSubsetSumDifference(const vector<int>& arr, int n) {
    int totSum = accumulate(arr.begin(), arr.end(), 0);
    vector<vector<int>> dp(n, vector<int>(totSum + 1, -1));
    int mini = INT_MAX;
    for (int s = 0; s <= totSum / 2; s++) {
        if (subsetSumUtil(n - 1, s, arr, dp)) mini = min(mini, abs(totSum - 2 * s));
    }
    return mini;
}

int main() {
    vector<int> arr = {1, 2, 3, 4};
    cout << minSubsetSumDifference(arr, arr.size()) << "\n";
    return 0;
}
