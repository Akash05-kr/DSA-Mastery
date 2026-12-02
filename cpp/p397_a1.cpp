#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestCommonSubstr(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        int ans = 0;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) {
                    dp[i][j] = 1 + dp[i - 1][j - 1];
                    ans = max(ans, dp[i][j]);
                } else {
                    dp[i][j] = 0;
                }
            }
        }
        return ans;
    }
};

int main() {
    Solution sol;
    cout << sol.longestCommonSubstr("abcde", "abfce") << "\n";
    return 0;
}
