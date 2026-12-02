#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countSubsets(const vector<int>& arr, int K) {
        int n = arr.size();
        vector<vector<int>> dp(n, vector<int>(K + 1, 0));
        dp[0][0] = (arr[0] == 0) ? 2 : 1;
        if (arr[0] != 0 && arr[0] <= K) dp[0][arr[0]] = 1;
        for (int i = 1; i < n; i++) {
            for (int t = 0; t <= K; t++) {
                int notTake = dp[i - 1][t];
                int take = (arr[i] <= t) ? dp[i - 1][t - arr[i]] : 0;
                dp[i][t] = take + notTake;
            }
        }
        return dp[n - 1][K];
    }
};

int main() {
    vector<int> arr = {1, 2, 2, 3};
    Solution obj;
    cout << obj.countSubsets(arr, 3) << "\n";
    return 0;
}
