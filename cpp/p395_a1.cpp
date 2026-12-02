#include <bits/stdc++.h>
using namespace std;

class Solution {
    int func(const string& s1, const string& s2, int i, int j, vector<vector<int>>& dp) {
        if (i < 0 || j < 0) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        if (s1[i] == s2[j]) return dp[i][j] = 1 + func(s1, s2, i - 1, j - 1, dp);
        return dp[i][j] = max(func(s1, s2, i, j - 1, dp), func(s1, s2, i - 1, j, dp));
    }
public:
    int lcs(const string& str1, const string& str2) {
        vector<vector<int>> dp(str1.size(), vector<int>(str2.size(), -1));
        return func(str1, str2, (int)str1.size() - 1, (int)str2.size() - 1, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.lcs("acd", "ced") << "\n";
    return 0;
}
