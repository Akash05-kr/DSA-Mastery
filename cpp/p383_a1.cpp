#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int solve(int i, int j1, int j2, int n, int m,
              const vector<vector<int>>& grid, vector<vector<vector<int>>>& dp) {
        if (j1 < 0 || j1 >= m || j2 < 0 || j2 >= m) return -1e9;
        if (i == n - 1) return (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
        if (dp[i][j1][j2] != -1) return dp[i][j1][j2];

        int curr = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
        int maxi = -1e9;
        for (int dj1 = -1; dj1 <= 1; dj1++) {
            for (int dj2 = -1; dj2 <= 1; dj2++) {
                maxi = max(maxi, curr + solve(i + 1, j1 + dj1, j2 + dj2, n, m, grid, dp));
            }
        }
        return dp[i][j1][j2] = maxi;
    }

    int maximumChocolates(int n, int m, const vector<vector<int>>& grid) {
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(m, vector<int>(m, -1)));
        return solve(0, 0, m - 1, n, m, grid, dp);
    }
};

int main() {
    vector<vector<int>> grid{{2, 3, 1, 2}, {3, 4, 2, 2}, {5, 6, 3, 5}};
    Solution obj;
    cout << obj.maximumChocolates(grid.size(), grid[0].size(), grid) << "\n";
    return 0;
}
