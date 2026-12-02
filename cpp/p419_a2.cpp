#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(int i, int j, const vector<int>& cuts, vector<vector<int>>& dp) {
        if (i > j) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int mini = INT_MAX;
        for (int ind = i; ind <= j; ind++) {
            int cost = cuts[j + 1] - cuts[i - 1] + solve(i, ind - 1, cuts, dp) + solve(ind + 1, j, cuts, dp);
            mini = min(mini, cost);
        }
        return dp[i][j] = mini;
    }
public:
    int minimumCost(int n, int c, vector<int> cuts) {
        cuts.push_back(n);
        cuts.insert(cuts.begin(), 0);
        sort(cuts.begin(), cuts.end());
        vector<vector<int>> dp(c + 1, vector<int>(c + 1, -1));
        return solve(1, c, cuts, dp);
    }
};

int main() {
    Solution sol;
    vector<int> cuts = {3, 5, 1, 4};
    cout << sol.minimumCost(7, cuts.size(), cuts) << "\n";
    return 0;
}
