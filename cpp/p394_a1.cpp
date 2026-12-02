#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(int ind, int len, const vector<int>& price, vector<vector<int>>& dp) {
        if (ind == 0) return len * price[0];
        if (dp[ind][len] != -1) return dp[ind][len];
        int notTake = solve(ind - 1, len, price, dp);
        int take = (ind + 1 <= len) ? price[ind] + solve(ind, len - (ind + 1), price, dp) : INT_MIN;
        return dp[ind][len] = max(notTake, take);
    }
public:
    int rodCutting(const vector<int>& price, int n) {
        vector<vector<int>> dp(n, vector<int>(n + 1, -1));
        return solve(n - 1, n, price, dp);
    }
};

int main() {
    vector<int> price = {1, 5, 8, 9, 10, 17, 17, 20};
    Solution obj;
    cout << obj.rodCutting(price, price.size()) << "\n";
    return 0;
}
