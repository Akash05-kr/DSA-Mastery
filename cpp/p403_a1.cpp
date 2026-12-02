#include <bits/stdc++.h>
using namespace std;

int editUtil(const string& s1, const string& s2, int i, int j, vector<vector<int>>& dp) {
    if (i < 0) return j + 1;
    if (j < 0) return i + 1;
    if (dp[i][j] != -1) return dp[i][j];
    if (s1[i] == s2[j]) return dp[i][j] = editUtil(s1, s2, i - 1, j - 1, dp);
    int rep = 1 + editUtil(s1, s2, i - 1, j - 1, dp);
    int del = 1 + editUtil(s1, s2, i - 1, j, dp);
    int ins = 1 + editUtil(s1, s2, i, j - 1, dp);
    return dp[i][j] = min({rep, del, ins});
}

int editDistance(const string& s1, const string& s2) {
    int n = s1.size(), m = s2.size();
    vector<vector<int>> dp(n, vector<int>(m, -1));
    return editUtil(s1, s2, n - 1, m - 1, dp);
}

int main() {
    cout << editDistance("horse", "ros") << "\n";
    return 0;
}
