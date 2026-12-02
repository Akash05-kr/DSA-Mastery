#include <bits/stdc++.h>
using namespace std;

long long solveMemo(const string& s, int i, int j, vector<vector<long long>>& dp) {
    if (i > j) return 0;
    if (i == j) return 1;
    if (dp[i][j] != -1) return dp[i][j];
    if (s[i] == s[j]) {
        return dp[i][j] = solveMemo(s, i + 1, j, dp) + solveMemo(s, i, j - 1, dp) + 1;
    }
    return dp[i][j] = solveMemo(s, i + 1, j, dp) + solveMemo(s, i, j - 1, dp) - solveMemo(s, i + 1, j - 1, dp);
}

long long countPalSubseqMemo(const string& s) {
    int n = (int)s.size();
    if (n == 0) return 0;
    vector<vector<long long>> dp(n, vector<long long>(n, -1));
    return solveMemo(s, 0, n - 1, dp);
}

int main() {
    cout << countPalSubseqMemo("aab") << "\n";
    cout << countPalSubseqMemo("abcd") << "\n";
    return 0;
}
