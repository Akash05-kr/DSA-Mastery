#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int solve(int i, int j, const vector<vector<int>>& triangle, int n, vector<vector<int>>& dp) {
        if (i == n - 1) return triangle[i][j];
        if (dp[i][j] != -1) return dp[i][j];
        int down = triangle[i][j] + solve(i + 1, j, triangle, n, dp);
        int diag = triangle[i][j] + solve(i + 1, j + 1, triangle, n, dp);
        return dp[i][j] = min(down, diag);
    }

    int minimumPathSum(const vector<vector<int>>& triangle) {
        int n = triangle.size();
        vector<vector<int>> dp(n, vector<int>(n, -1));
        return solve(0, 0, triangle, n, dp);
    }
};

int main() {
    vector<vector<int>> triangle{{1}, {2, 3}, {3, 6, 7}, {8, 9, 6, 10}};
    Solution obj;
    cout << obj.minimumPathSum(triangle) << "\n";
    return 0;
}
