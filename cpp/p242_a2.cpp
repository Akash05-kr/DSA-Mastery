#include <bits/stdc++.h>
using namespace std;

int partitionDesc(vector<int>& nums, int left, int right) {
    int pivotIdx = left + (right - left) / 2;
    int pivot = nums[pivotIdx];
    swap(nums[left], nums[pivotIdx]);
    int ind = left + 1;
    for (int i = left + 1; i <= right; i++) {
        if (nums[i] > pivot) swap(nums[i], nums[ind++]);
    }
    swap(nums[left], nums[ind - 1]);
    return ind - 1;
}

int kthLargestQuickSelect(vector<int> nums, int k) {
    int n = (int)nums.size();
    if (k <= 0 || k > n) return -1;
    int left = 0, right = n - 1;
    while (left <= right) {
        int p = partitionDesc(nums, left, right);
        if (p == k - 1) return nums[p];
        if (p > k - 1) right = p - 1;
        else left = p + 1;
    }
    return -1;
}

int main() {
    cout << kthLargestQuickSelect({3, 2, 1, 5, 6, 4}, 2) << "\n";
    cout << kthLargestQuickSelect({-5, 4, 1, 2, -3}, 5) << "\n";
    return 0;
}
