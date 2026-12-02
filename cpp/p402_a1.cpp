#include <bits/stdc++.h>
using namespace std;

class Solution {
    long long helper(int i, int j, const string& s, const string& t, vector<vector<long long>>& dp) {
        if (j == (int)t.size()) return 1;
        if (i == (int)s.size()) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        if (s[i] == t[j]) return dp[i][j] = helper(i + 1, j + 1, s, t, dp) + helper(i + 1, j, s, t, dp);
        return dp[i][j] = helper(i + 1, j, s, t, dp);
    }
public:
    int numDistinct(const string& s, const string& t) {
        vector<vector<long long>> dp(s.size(), vector<long long>(t.size(), -1));
        return (int)helper(0, 0, s, t, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.numDistinct("babgbag", "bag") << "\n";
    return 0;
}
