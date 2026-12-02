#include <bits/stdc++.h>
using namespace std;

bool existsSubseqHelper(int idx, int sum, int pickedCount, const vector<int>& nums) {
    if (idx == (int)nums.size()) {
        return sum == 0 && pickedCount > 0;
    }
    if (existsSubseqHelper(idx + 1, sum - nums[idx], pickedCount + 1, nums)) return true;
    return existsSubseqHelper(idx + 1, sum, pickedCount, nums);
}

bool checkSubsequenceSum(const vector<int>& nums, int k) {
    return existsSubseqHelper(0, k, 0, nums);
}

int main() {
    cout << boolalpha << checkSubsequenceSum({1, 2, 3, 4, 5}, 8) << "\n";
    cout << boolalpha << checkSubsequenceSum({4, 3, 9, 2}, 10) << "\n";
    cout << boolalpha << checkSubsequenceSum({1, 2}, 0) << "\n";
    return 0;
}
