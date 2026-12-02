#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int solve(int ind, int target, const vector<int>& arr, vector<vector<int>>& dp) {
        if (ind == 0) {
            if (target == 0 && arr[0] == 0) return 2;
            if (target == 0 || target == arr[0]) return 1;
            return 0;
        }
        if (dp[ind][target] != -1) return dp[ind][target];
        int notTake = solve(ind - 1, target, arr, dp);
        int take = (arr[ind] <= target) ? solve(ind - 1, target - arr[ind], arr, dp) : 0;
        return dp[ind][target] = take + notTake;
    }

    int countSubsets(const vector<int>& arr, int K) {
        int n = arr.size();
        vector<vector<int>> dp(n, vector<int>(K + 1, -1));
        return solve(n - 1, K, arr, dp);
    }
};

int main() {
    vector<int> arr = {1, 2, 2, 3};
    Solution obj;
    cout << obj.countSubsets(arr, 3) << "\n";
    return 0;
}
