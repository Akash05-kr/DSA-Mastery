#include <bits/stdc++.h>
using namespace std;

class Solution {
    int getAns(const vector<int>& Arr, int ind, int buy, int n, int fee, vector<vector<int>>& dp) {
        if (ind == n) return 0;
        if (dp[ind][buy] != -1) return dp[ind][buy];
        if (buy == 0) return dp[ind][buy] = max(getAns(Arr, ind + 1, 0, n, fee, dp), -Arr[ind] + getAns(Arr, ind + 1, 1, n, fee, dp));
        return dp[ind][buy] = max(getAns(Arr, ind + 1, 1, n, fee, dp), Arr[ind] - fee + getAns(Arr, ind + 1, 0, n, fee, dp));
    }
public:
    int maximumProfit(int n, int fee, const vector<int>& Arr) {
        vector<vector<int>> dp(n, vector<int>(2, -1));
        return getAns(Arr, 0, 0, n, fee, dp);
    }
};

int main() {
    Solution obj;
    vector<int> prices = {1, 3, 2, 8, 4, 9};
    cout << obj.maximumProfit(prices.size(), 2, prices) << "\n";
    return 0;
}
