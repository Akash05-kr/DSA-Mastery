#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numDistinct(const string& s, const string& t) {
        int n = s.size(), m = t.size();
        vector<vector<unsigned long long>> dp(n + 1, vector<unsigned long long>(m + 1, 0));
        for (int i = 0; i <= n; i++) dp[i][m] = 1;
        for (int i = n - 1; i >= 0; i--) {
            for (int j = m - 1; j >= 0; j--) {
                dp[i][j] = dp[i + 1][j];
                if (s[i] == t[j]) dp[i][j] += dp[i + 1][j + 1];
            }
        }
        return (int)dp[0][0];
    }
};

int main() {
    Solution sol;
    cout << sol.numDistinct("babgbag", "bag") << "\n";
    return 0;
}
