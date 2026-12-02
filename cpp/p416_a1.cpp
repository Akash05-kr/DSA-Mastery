#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findNumberOfLIS(const vector<int>& arr) {
        int n = arr.size();
        if (n == 0) return 0;
        vector<int> dp(n, 1), ct(n, 1);
        int maxi = 1;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (arr[j] < arr[i] && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1;
                    ct[i] = ct[j];
                } else if (arr[j] < arr[i] && dp[j] + 1 == dp[i]) {
                    ct[i] += ct[j];
                }
            }
            maxi = max(maxi, dp[i]);
        }
        int countLIS = 0;
        for (int i = 0; i < n; i++) {
            if (dp[i] == maxi) countLIS += ct[i];
        }
        return countLIS;
    }
};

int main() {
    Solution sol;
    cout << sol.findNumberOfLIS({1, 5, 4, 3, 2, 6, 7, 2}) << "\n";
    return 0;
}
