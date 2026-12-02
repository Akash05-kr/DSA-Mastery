#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int LIS(const vector<int>& nums) {
        if (nums.empty()) return 0;
        vector<int> temp;
        temp.push_back(nums[0]);
        for (size_t i = 1; i < nums.size(); i++) {
            if (nums[i] > temp.back()) {
                temp.push_back(nums[i]);
            } else {
                auto it = lower_bound(temp.begin(), temp.end(), nums[i]);
                *it = nums[i];
            }
        }
        return static_cast<int>(temp.size());
    }
};

int main() {
    Solution sol;
    cout << sol.LIS({10, 9, 2, 5, 3, 7, 101, 18}) << "\n";
    return 0;
}
