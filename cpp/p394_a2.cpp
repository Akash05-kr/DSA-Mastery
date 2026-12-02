#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int rodCutting(const vector<int>& price, int n) {
        vector<vector<int>> dp(n, vector<int>(n + 1, 0));
        for (int len = 0; len <= n; len++) dp[0][len] = len * price[0];
        for (int ind = 1; ind < n; ind++) {
            int rodLen = ind + 1;
            for (int len = 1; len <= n; len++) {
                int notTaken = dp[ind - 1][len];
                int taken = (rodLen <= len) ? price[ind] + dp[ind][len - rodLen] : INT_MIN;
                dp[ind][len] = max(notTaken, taken);
            }
        }
        return dp[n - 1][n];
    }
};

int main() {
    vector<int> price = {2, 4, 6, 8};
    Solution sol;
    cout << sol.rodCutting(price, price.size()) << "\n";
    return 0;
}
