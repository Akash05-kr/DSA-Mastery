#include <bits/stdc++.h>
using namespace std;

long countWaysUtil(const vector<int>& arr, int ind, int T, vector<vector<long>>& dp) {
    if (ind == 0) return (T % arr[0] == 0);
    if (dp[ind][T] != -1) return dp[ind][T];
    long notTaken = countWaysUtil(arr, ind - 1, T, dp);
    long taken = (arr[ind] <= T) ? countWaysUtil(arr, ind, T - arr[ind], dp) : 0;
    return dp[ind][T] = notTaken + taken;
}

long countWaysToMakeChange(const vector<int>& arr, int n, int T) {
    vector<vector<long>> dp(n, vector<long>(T + 1, -1));
    return countWaysUtil(arr, n - 1, T, dp);
}

int main() {
    vector<int> arr = {1, 2, 3};
    cout << countWaysToMakeChange(arr, arr.size(), 4) << "\n";
    return 0;
}
