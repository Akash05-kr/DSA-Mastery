#include <bits/stdc++.h>
using namespace std;

class Solution {
    bool isAllStars(const string& s, int i) {
        for (int k = 0; k <= i; k++) if (s[k] != '*') return false;
        return true;
    }
    bool solve(int i, int j, const string& s1, const string& s2, vector<vector<int>>& dp) {
        if (i < 0 && j < 0) return true;
        if (i < 0 && j >= 0) return false;
        if (j < 0 && i >= 0) return isAllStars(s1, i);
        if (dp[i][j] != -1) return dp[i][j];
        if (s1[i] == s2[j] || s1[i] == '?') {
            dp[i][j] = solve(i - 1, j - 1, s1, s2, dp) ? 1 : 0;
            return dp[i][j] != 0;
        }
        if (s1[i] == '*') {
            dp[i][j] = (solve(i - 1, j, s1, s2, dp) || solve(i, j - 1, s1, s2, dp)) ? 1 : 0;
            return dp[i][j] != 0;
        }
        dp[i][j] = 0;
        return false;
    }
public:
    bool wildcardMatching(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<vector<int>> dp(n, vector<int>(m, -1));
        return solve(n - 1, m - 1, s1, s2, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.wildcardMatching("ab*cd", "abdefcd") << "\n";
    return 0;
}
