#include <bits/stdc++.h>
using namespace std;

class Solution {
    int func(int i, int prevInd, const vector<int>& arr, vector<vector<int>>& dp) {
        if (i == (int)arr.size()) return 0;
        if (dp[i][prevInd + 1] != -1) return dp[i][prevInd + 1];
        int notTake = func(i + 1, prevInd, arr, dp);
        int take = (prevInd == -1 || arr[i] > arr[prevInd]) ? 1 + func(i + 1, i, arr, dp) : 0;
        return dp[i][prevInd + 1] = max(take, notTake);
    }
public:
    int LIS(const vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> dp(n, vector<int>(n + 1, -1));
        return func(0, -1, nums, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.LIS({10, 9, 2, 5, 3, 7, 101, 18}) << "\n";
    return 0;
}
