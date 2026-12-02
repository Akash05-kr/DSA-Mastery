#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minCut(const string& s) {
        int n = s.size();
        vector<vector<bool>> isPal(n, vector<bool>(n, false));
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                isPal[i][j] = (s[i] == s[j]) && (j - i <= 2 || isPal[i + 1][j - 1]);
            }
        }
        vector<int> dp(n + 1, 0);
        dp[n] = -1;
        for (int i = n - 1; i >= 0; i--) {
            int mini = INT_MAX;
            for (int j = i; j < n; j++) {
                if (isPal[i][j]) mini = min(mini, 1 + dp[j + 1]);
            }
            dp[i] = mini;
        }
        return dp[0];
    }
};

int main() {
    Solution sol;
    cout << sol.minCut("aab") << "\n";
    return 0;
}
