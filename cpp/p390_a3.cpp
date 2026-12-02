#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minimumElements(const vector<int>& coins, int T) {
        vector<int> dp(T + 1, 1e9);
        dp[0] = 0;
        for (int coin : coins) {
            for (int t = coin; t <= T; t++) {
                dp[t] = min(dp[t], 1 + dp[t - coin]);
            }
        }
        return dp[T] >= 1e9 ? -1 : dp[T];
    }
};

int main() {
    Solution sol;
    cout << sol.minimumElements({1, 2, 5}, 11) << "\n";
    return 0;
}
