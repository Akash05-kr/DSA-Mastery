#include <bits/stdc++.h>
using namespace std;

static constexpr int MOD = 1000000007;

int evaluateExp(const string& exp) {
    int n = exp.size();
    vector<vector<vector<long long>>> dp(n, vector<vector<long long>>(n, vector<long long>(2, 0)));
    for (int i = 0; i < n; i += 2) {
        dp[i][i][1] = (exp[i] == 'T');
        dp[i][i][0] = (exp[i] == 'F');
    }
    for (int len = 3; len <= n; len += 2) {
        for (int i = 0; i + len - 1 < n; i += 2) {
            int j = i + len - 1;
            for (int k = i + 1; k <= j - 1; k += 2) {
                long long lT = dp[i][k - 1][1], lF = dp[i][k - 1][0];
                long long rT = dp[k + 1][j][1], rF = dp[k + 1][j][0];
                if (exp[k] == '&') {
                    dp[i][j][1] = (dp[i][j][1] + lT * rT) % MOD;
                    dp[i][j][0] = (dp[i][j][0] + lF * rT + lT * rF + lF * rF) % MOD;
                } else if (exp[k] == '|') {
                    dp[i][j][1] = (dp[i][j][1] + lT * rT + lT * rF + lF * rT) % MOD;
                    dp[i][j][0] = (dp[i][j][0] + lF * rF) % MOD;
                } else {
                    dp[i][j][1] = (dp[i][j][1] + lT * rF + lF * rT) % MOD;
                    dp[i][j][0] = (dp[i][j][0] + lT * rT + lF * rF) % MOD;
                }
            }
        }
    }
    return static_cast<int>(dp[0][n - 1][1]);
}

int main() {
    cout << evaluateExp("F|T^F") << "\n";
    return 0;
}
