#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(int i, int j, const vector<int>& nums) {
        if (i > j) return 0;
        int maxi = INT_MIN;
        for (int k = i; k <= j; k++) {
            int coins = nums[i - 1] * nums[k] * nums[j + 1] + solve(i, k - 1, nums) + solve(k + 1, j, nums);
            maxi = max(maxi, coins);
        }
        return maxi;
    }
public:
    int maxCoins(vector<int> nums) {
        int n = nums.size();
        nums.insert(nums.begin(), 1);
        nums.push_back(1);
        return solve(1, n, nums);
    }
};

int main() {
    Solution sol;
    cout << sol.maxCoins({3, 1, 5, 8}) << "\n";
    return 0;
}
