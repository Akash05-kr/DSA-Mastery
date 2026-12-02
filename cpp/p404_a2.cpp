#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool wildcardMatching(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<vector<bool>> dp(n + 1, vector<bool>(m + 1, false));
        dp[0][0] = true;
        for (int i = 1; i <= n; i++) dp[i][0] = dp[i - 1][0] && (s1[i - 1] == '*');
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1] || s1[i - 1] == '?') dp[i][j] = dp[i - 1][j - 1];
                else if (s1[i - 1] == '*') dp[i][j] = dp[i - 1][j] || dp[i][j - 1];
                else dp[i][j] = false;
            }
        }
        return dp[n][m];
    }
};

int main() {
    Solution sol;
    cout << sol.wildcardMatching("ab*cd", "abdefcd") << "\n";
    return 0;
}
