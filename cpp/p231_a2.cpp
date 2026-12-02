#include <bits/stdc++.h>
using namespace std;

int atMostOdd(const vector<int>& nums, int k) {
    if (k < 0) return 0;
    int left = 0, odds = 0, res = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (nums[right] & 1) odds++;
        while (odds > k) {
            if (nums[left++] & 1) odds--;
        }
        res += (right - left + 1);
    }
    return res;
}

int numberOfSubarrays(const vector<int>& nums, int k) {
    return atMostOdd(nums, k) - atMostOdd(nums, k - 1);
}

int main() {
    cout << numberOfSubarrays({1, 1, 2, 1, 1}, 3) << "\n";
    cout << numberOfSubarrays({4, 8, 2}, 1) << "\n";
    return 0;
}
