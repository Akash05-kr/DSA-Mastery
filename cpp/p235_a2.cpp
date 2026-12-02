#include <bits/stdc++.h>
using namespace std;

int atMostKDistinct(const vector<int>& nums, int k) {
    if (k <= 0) return 0;
    unordered_map<int, int> freq;
    int left = 0, distinct = 0, count = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (freq[nums[right]]++ == 0) distinct++;
        while (distinct > k) {
            if (--freq[nums[left]] == 0) distinct--;
            left++;
        }
        count += (right - left + 1);
    }
    return count;
}

int subarraysWithKDistinct(const vector<int>& nums, int k) {
    return atMostKDistinct(nums, k) - atMostKDistinct(nums, k - 1);
}

int main() {
    cout << subarraysWithKDistinct({1, 2, 1, 2, 3}, 2) << "\n";
    cout << subarraysWithKDistinct({1, 2, 1, 3, 4}, 3) << "\n";
    return 0;
}
