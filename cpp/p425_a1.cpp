#include <bits/stdc++.h>
using namespace std;

int countSquares(int n, int m, const vector<vector<int>>& arr) {
    vector<vector<int>> dp(n, vector<int>(m, 0));
    for (int j = 0; j < m; j++) dp[0][j] = arr[0][j];
    for (int i = 0; i < n; i++) dp[i][0] = arr[i][0];
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            if (arr[i][j] == 0) dp[i][j] = 0;
            else dp[i][j] = 1 + min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
        }
    }
    int total = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) total += dp[i][j];
    }
    return total;
}

int main() {
    vector<vector<int>> arr = {{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}};
    cout << countSquares(3, 4, arr) << "\n";
    return 0;
}
