#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int frogJump(const vector<int>& height) {
        int n = height.size();
        if (n <= 1) return 0;
        vector<int> dp(n, INT_MAX);
        dp[0] = 0;
        for (int i = 1; i < n; i++) {
            int jumpOne = dp[i - 1] + abs(height[i] - height[i - 1]);
            int jumpTwo = (i > 1) ? dp[i - 2] + abs(height[i] - height[i - 2]) : INT_MAX;
            dp[i] = min(jumpOne, jumpTwo);
        }
        return dp[n - 1];
    }
};

int main() {
    vector<int> h = {30, 10, 60, 10, 60, 50};
    Solution sol;
    cout << sol.frogJump(h) << "\n";
    return 0;
}
