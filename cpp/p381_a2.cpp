#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minimumPathSum(const vector<vector<int>>& triangle, int n) {
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int j = 0; j < n; j++) dp[n - 1][j] = triangle[n - 1][j];
        for (int i = n - 2; i >= 0; i--) {
            for (int j = i; j >= 0; j--) {
                dp[i][j] = triangle[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1]);
            }
        }
        return dp[0][0];
    }
};

int main() {
    vector<vector<int>> triangle{{1}, {2, 3}, {3, 6, 7}, {8, 9, 6, 10}};
    Solution obj;
    cout << obj.minimumPathSum(triangle, triangle.size()) << "\n";
    return 0;
}
