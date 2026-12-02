#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, 0));
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (i == 0 && j == 0) dp[i][j] = matrix[i][j];
                else {
                    int up = (i > 0) ? dp[i - 1][j] : (int)1e9;
                    int left = (j > 0) ? dp[i][j - 1] : (int)1e9;
                    dp[i][j] = matrix[i][j] + min(up, left);
                }
            }
        }
        return dp[n - 1][m - 1];
    }
};

int main() {
    vector<vector<int>> matrix{{5, 9, 6}, {11, 5, 2}};
    Solution obj;
    cout << obj.minPathSum(matrix) << "\n";
    return 0;
}
