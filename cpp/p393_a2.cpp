#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int unboundedKnapsack(int n, int W, const vector<int>& val, const vector<int>& wt) {
        vector<vector<int>> dp(n, vector<int>(W + 1, 0));
        for (int cap = wt[0]; cap <= W; cap++) dp[0][cap] = (cap / wt[0]) * val[0];
        for (int ind = 1; ind < n; ind++) {
            for (int cap = 0; cap <= W; cap++) {
                int notTaken = dp[ind - 1][cap];
                int taken = (wt[ind] <= cap) ? val[ind] + dp[ind][cap - wt[ind]] : INT_MIN;
                dp[ind][cap] = max(notTaken, taken);
            }
        }
        return dp[n - 1][W];
    }
};

int main() {
    vector<int> wt = {2, 4, 6}, val = {5, 11, 13};
    Solution obj;
    cout << obj.unboundedKnapsack(wt.size(), 10, val, wt) << "\n";
    return 0;
}
