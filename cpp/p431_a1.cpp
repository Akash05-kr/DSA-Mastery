#include <bits/stdc++.h>
using namespace std;

int findMaximumXOR(const vector<int>& nums) {
    int best = 0;
    int n = nums.size();
    for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++) {
            best = max(best, nums[i] ^ nums[j]);
        }
    }
    return best;
}

int main() {
    vector<int> nums = {3, 10, 5, 25, 2, 8};
    cout << findMaximumXOR(nums) << "\n";
    return 0;
}
