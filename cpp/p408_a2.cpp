#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int stockProfit(const vector<int>& Arr) {
        int n = Arr.size();
        vector<vector<int>> dp(n + 2, vector<int>(2, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            dp[ind][0] = max(dp[ind + 1][0], -Arr[ind] + dp[ind + 1][1]);
            dp[ind][1] = max(dp[ind + 1][1], Arr[ind] + dp[ind + 2][0]);
        }
        return dp[0][0];
    }
};

int main() {
    Solution obj;
    cout << obj.stockProfit({4, 9, 0, 4, 10}) << "\n";
    return 0;
}
