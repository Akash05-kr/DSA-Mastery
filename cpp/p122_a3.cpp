#include <bits/stdc++.h>
using namespace std;

long long countPalSubseqTab(const string& s) {
    int n = (int)s.size();
    if (n == 0) return 0;
    vector<vector<long long>> dp(n, vector<long long>(n, 0));
    for (int i = 0; i < n; i++) dp[i][i] = 1;
    for (int len = 2; len <= n; len++) {
        for (int i = 0; i <= n - len; i++) {
            int j = i + len - 1;
            if (s[i] == s[j]) dp[i][j] = dp[i + 1][j] + dp[i][j - 1] + 1;
            else dp[i][j] = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1];
        }
    }
    return dp[0][n - 1];
}

int main() {
    cout << countPalSubseqTab("aab") << "\n";
    cout << countPalSubseqTab("abcd") << "\n";
    return 0;
}
