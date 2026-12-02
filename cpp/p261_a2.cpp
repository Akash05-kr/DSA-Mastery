#include <bits/stdc++.h>
using namespace std;

int jumpDP(const vector<int>& nums) {
    int n = (int)nums.size();
    vector<int> dp(n, INT_MAX);
    dp[0] = 0;
    for (int i = 0; i < n; i++) {
        if (dp[i] == INT_MAX) continue;
        for (int j = 1; j <= nums[i] && i + j < n; j++) {
            dp[i + j] = min(dp[i + j], dp[i] + 1);
        }
    }
    return dp[n - 1];
}

int main() {
    cout << jumpDP({2, 3, 1, 1, 4}) << "\n";
    return 0;
}
