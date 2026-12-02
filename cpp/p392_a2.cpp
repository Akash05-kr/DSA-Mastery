#include <bits/stdc++.h>
using namespace std;

long countWaysToMakeChange(const vector<int>& arr, int n, int T) {
    vector<vector<long>> dp(n, vector<long>(T + 1, 0));
    for (int i = 0; i <= T; i++) if (i % arr[0] == 0) dp[0][i] = 1;
    for (int ind = 1; ind < n; ind++) {
        for (int target = 0; target <= T; target++) {
            long notTaken = dp[ind - 1][target];
            long taken = (arr[ind] <= target) ? dp[ind][target - arr[ind]] : 0;
            dp[ind][target] = notTaken + taken;
        }
    }
    return dp[n - 1][T];
}

int main() {
    vector<int> arr = {1, 2, 3};
    cout << countWaysToMakeChange(arr, arr.size(), 4) << "\n";
    return 0;
}
