#include <bits/stdc++.h>
using namespace std;

class Solution {
    int getAns(const vector<int>& Arr, int ind, int buy, int n, vector<vector<int>>& dp) {
        if (ind >= n) return 0;
        if (dp[ind][buy] != -1) return dp[ind][buy];
        if (buy == 0) return dp[ind][buy] = max(getAns(Arr, ind + 1, 0, n, dp), -Arr[ind] + getAns(Arr, ind + 1, 1, n, dp));
        return dp[ind][buy] = max(getAns(Arr, ind + 1, 1, n, dp), Arr[ind] + getAns(Arr, ind + 2, 0, n, dp));
    }
public:
    int stockProfit(const vector<int>& Arr) {
        int n = Arr.size();
        vector<vector<int>> dp(n, vector<int>(2, -1));
        return getAns(Arr, 0, 0, n, dp);
    }
};

int main() {
    Solution obj;
    cout << obj.stockProfit({4, 9, 0, 4, 10}) << "\n";
    return 0;
}
