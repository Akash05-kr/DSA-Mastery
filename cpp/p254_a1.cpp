#include <bits/stdc++.h>
using namespace std;

int assignCookiesDP(vector<int> g, vector<int> s) {
    sort(g.begin(), g.end());
    sort(s.begin(), s.end());
    int n = (int)g.size(), m = (int)s.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
    for (int i = n - 1; i >= 0; i--) {
        for (int j = m - 1; j >= 0; j--) {
            int skip = dp[i][j + 1];
            int take = (s[j] >= g[i]) ? 1 + dp[i + 1][j + 1] : 0;
            dp[i][j] = max(skip, take);
        }
    }
    return dp[0][0];
}

int main() {
    cout << assignCookiesDP({1, 2}, {1, 2, 3}) << "\n";
    return 0;
}
