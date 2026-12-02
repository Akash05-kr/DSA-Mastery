#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> largestDivisibleSubset(vector<int> nums) {
        int n = nums.size();
        if (n == 0) return {};
        sort(nums.begin(), nums.end());
        vector<int> dp(n, 1), parent(n);
        int maxLen = 0, lastIndex = 0;
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            for (int prevInd = 0; prevInd < i; prevInd++) {
                if (nums[i] % nums[prevInd] == 0 && dp[prevInd] + 1 > dp[i]) {
                    dp[i] = dp[prevInd] + 1;
                    parent[i] = prevInd;
                }
            }
            if (dp[i] > maxLen) {
                maxLen = dp[i];
                lastIndex = i;
            }
        }
        vector<int> ans;
        int i = lastIndex;
        while (parent[i] != i) {
            ans.push_back(nums[i]);
            i = parent[i];
        }
        ans.push_back(nums[i]);
        reverse(ans.begin(), ans.end());
        return ans;
    }
};

int main() {
    Solution sol;
    vector<int> ans = sol.largestDivisibleSubset({3, 5, 10, 20});
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
