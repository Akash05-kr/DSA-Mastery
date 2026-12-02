#include <bits/stdc++.h>
using namespace std;

static constexpr int MOD = 1000000007;

int solveMemo(int i, int j, int isTrue, const string& exp, vector<vector<vector<int>>>& dp) {
    if (i > j) return 0;
    if (i == j) return isTrue ? (exp[i] == 'T') : (exp[i] == 'F');
    if (dp[i][j][isTrue] != -1) return dp[i][j][isTrue];
    long long ways = 0;
    for (int k = i + 1; k <= j - 1; k += 2) {
        long long lT = solveMemo(i, k - 1, 1, exp, dp);
        long long lF = solveMemo(i, k - 1, 0, exp, dp);
        long long rT = solveMemo(k + 1, j, 1, exp, dp);
        long long rF = solveMemo(k + 1, j, 0, exp, dp);
        if (exp[k] == '&') ways += isTrue ? (lT * rT) : (lF * rT + lT * rF + lF * rF);
        else if (exp[k] == '|') ways += isTrue ? (lT * rT + lT * rF + lF * rT) : (lF * rF);
        else ways += isTrue ? (lT * rF + lF * rT) : (lT * rT + lF * rF);
        ways %= MOD;
    }
    return dp[i][j][isTrue] = static_cast<int>(ways);
}

int evaluateExp(const string& exp) {
    int n = exp.size();
    vector<vector<vector<int>>> dp(n, vector<vector<int>>(n, vector<int>(2, -1)));
    return solveMemo(0, n - 1, 1, exp, dp);
}

int main() {
    cout << evaluateExp("F|T^F") << "\n";
    return 0;
}
