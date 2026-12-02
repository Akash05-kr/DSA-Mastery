#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maximumProfit(int n, int fee, const vector<int>& Arr) {
        vector<vector<int>> dp(n + 1, vector<int>(2, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            dp[ind][0] = max(dp[ind + 1][0], -Arr[ind] + dp[ind + 1][1]);
            dp[ind][1] = max(dp[ind + 1][1], Arr[ind] - fee + dp[ind + 1][0]);
        }
        return dp[0][0];
    }
};

int main() {
    Solution obj;
    vector<int> prices = {1, 3, 2, 8, 4, 9};
    cout << obj.maximumProfit(prices.size(), 2, prices) << "\n";
    return 0;
}
