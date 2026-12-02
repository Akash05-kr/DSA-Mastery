#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, 0));
        dp[n - 1] = matrix[n - 1];
        for (int row = n - 2; row >= 0; row--) {
            for (int col = 0; col < m; col++) {
                int down = dp[row + 1][col];
                int downLeft = (col > 0) ? dp[row + 1][col - 1] : (int)1e9;
                int downRight = (col < m - 1) ? dp[row + 1][col + 1] : (int)1e9;
                dp[row][col] = matrix[row][col] + min({down, downLeft, downRight});
            }
        }
        return *min_element(dp[0].begin(), dp[0].end());
    }
};

int main() {
    vector<vector<int>> matrix{{1, 4, 3, 1}, {2, 3, -1, -1}, {1, 1, -1, 8}};
    Solution obj;
    cout << obj.minFallingPathSum(matrix) << "\n";
    return 0;
}
