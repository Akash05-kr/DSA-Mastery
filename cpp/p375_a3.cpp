#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxSum(const vector<int>& nums) {
        if (nums.empty()) return 0;
        int prev2 = 0, prev = nums[0];
        for (int i = 1; i < (int)nums.size(); i++) {
            int cur = max(nums[i] + prev2, prev);
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
};

int main() {
    vector<int> arr = {3, 2, 5, 10, 7};
    Solution obj;
    cout << obj.maxSum(arr) << "\n";
    return 0;
}
