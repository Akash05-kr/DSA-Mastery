#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int solve(int i, const vector<int>& height, vector<int>& dp) {
        if (i == 0) return 0;
        if (dp[i] != -1) return dp[i];
        int jumpOne = solve(i - 1, height, dp) + abs(height[i] - height[i - 1]);
        int jumpTwo = INT_MAX;
        if (i > 1) jumpTwo = solve(i - 2, height, dp) + abs(height[i] - height[i - 2]);
        return dp[i] = min(jumpOne, jumpTwo);
    }

    int frogJump(vector<int>& height) {
        int n = height.size();
        if (n <= 1) return 0;
        vector<int> dp(n, -1);
        return solve(n - 1, height, dp);
    }
};

int main() {
    vector<int> h = {30, 10, 60, 10, 60, 50};
    Solution sol;
    cout << sol.frogJump(h) << "\n";
    return 0;
}
