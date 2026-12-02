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

bool canPartition(int n, const vector<int>& arr) {
    int totalSum = accumulate(arr.begin(), arr.end(), 0);
    if (totalSum % 2 != 0) return false;
    int target = totalSum / 2;
    vector<vector<int>> dp(n, vector<int>(target + 1, -1));
    return subsetSumUtil(n - 1, target, arr, dp);
}

int main() {
    vector<int> arr = {2, 3, 3, 3, 4, 5};
    if (canPartition(arr.size(), arr))
        cout << "The Array can be partitioned into two equal subsets\n";
    else
        cout << "The Array cannot be partitioned into two equal subsets\n";
    return 0;
}
