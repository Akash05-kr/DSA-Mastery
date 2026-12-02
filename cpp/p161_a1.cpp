#include <bits/stdc++.h>
using namespace std;

int countSubseqHelper(int idx, int sum, int pickedCount, const vector<int>& nums) {
    if (idx == (int)nums.size()) {
        return (sum == 0 && pickedCount > 0) ? 1 : 0;
    }
    int take = countSubseqHelper(idx + 1, sum - nums[idx], pickedCount + 1, nums);
    int notTake = countSubseqHelper(idx + 1, sum, pickedCount, nums);
    return take + notTake;
}

int countSubsequencesWithSumK(const vector<int>& nums, int k) {
    return countSubseqHelper(0, k, 0, nums);
}

int main() {
    cout << countSubsequencesWithSumK({4, 9, 2, 5, 1}, 10) << "\n";
    cout << countSubsequencesWithSumK({4, 2, 10, 5, 1, 3}, 5) << "\n";
    cout << countSubsequencesWithSumK({0, 5}, 5) << "\n"; // Zero element check!
    return 0;
}
