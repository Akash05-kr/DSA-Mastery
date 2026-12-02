#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int LongestBitonicSequence(const vector<int>& arr) {
        int n = arr.size();
        vector<int> LIS_dp(n, 1), LDS_dp(n, 1);
        for (int i = 0; i < n; i++) {
            for (int prev = 0; prev < i; prev++) {
                if (arr[prev] < arr[i] && LIS_dp[i] < LIS_dp[prev] + 1)
                    LIS_dp[i] = LIS_dp[prev] + 1;
            }
        }
        int maxLen = 0;
        for (int i = n - 1; i >= 0; i--) {
            for (int next = n - 1; next > i; next--) {
                if (arr[next] < arr[i] && LDS_dp[i] < LDS_dp[next] + 1)
                    LDS_dp[i] = LDS_dp[next] + 1;
            }
            maxLen = max(maxLen, LIS_dp[i] + LDS_dp[i] - 1);
        }
        return maxLen;
    }
};

int main() {
    Solution sol;
    cout << sol.LongestBitonicSequence({5, 1, 4, 2, 3, 6, 8, 7}) << "\n";
    return 0;
}
