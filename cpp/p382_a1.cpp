#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int dfs(int row, int col, const vector<vector<int>>& matrix, vector<vector<int>>& dp) {
        int n = matrix.size(), m = matrix[0].size();
        if (col < 0 || col >= m) return 1e9;
        if (row == n - 1) return matrix[row][col];
        if (dp[row][col] != INT_MAX) return dp[row][col];
        int down = dfs(row + 1, col, matrix, dp);
        int downLeft = dfs(row + 1, col - 1, matrix, dp);
        int downRight = dfs(row + 1, col + 1, matrix, dp);
        return dp[row][col] = matrix[row][col] + min({down, downLeft, downRight});
    }

    int minFallingPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, INT_MAX));
        int ans = 1e9;
        for (int col = 0; col < m; col++) ans = min(ans, dfs(0, col, matrix, dp));
        return ans;
    }
};

int main() {
    vector<vector<int>> matrix{{1, 4, 3, 1}, {2, 3, -1, -1}, {1, 1, -1, 8}};
    Solution obj;
    cout << obj.minFallingPathSum(matrix) << "\n";
    return 0;
}
