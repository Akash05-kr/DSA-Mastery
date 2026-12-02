#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countSubsets(const vector<int>& arr, int K) {
        vector<int> dp(K + 1, 0);
        dp[0] = 1;
        if (arr[0] <= K) dp[arr[0]]++;
        for (int i = 1; i < (int)arr.size(); i++) {
            for (int t = K; t >= arr[i]; t--) dp[t] += dp[t - arr[i]];
        }
        return dp[K];
    }
};

int main() {
    vector<int> arr = {1, 2, 2, 3};
    Solution obj;
    cout << obj.countSubsets(arr, 3) << "\n";
    return 0;
}
