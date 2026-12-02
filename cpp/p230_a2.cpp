#include <bits/stdc++.h>
using namespace std;

int atMostBinarySum(const vector<int>& nums, int k) {
    if (k < 0) return 0;
    int left = 0, sum = 0, count = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        sum += nums[right];
        while (sum > k) sum -= nums[left++];
        count += (right - left + 1);
    }
    return count;
}

int numSubarraysWithSum(const vector<int>& nums, int goal) {
    return atMostBinarySum(nums, goal) - atMostBinarySum(nums, goal - 1);
}

int main() {
    cout << numSubarraysWithSum({1, 0, 0, 1, 1, 0}, 2) << "\n";
    cout << numSubarraysWithSum({0, 0, 0, 0, 0, 0}, 0) << "\n";
    return 0;
}
