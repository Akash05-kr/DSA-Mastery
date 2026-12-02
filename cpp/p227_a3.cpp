#include <bits/stdc++.h>
using namespace std;

int longestOnes(const vector<int>& nums, int k) {
    int left = 0, zeros = 0, maxLen = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (nums[right] == 0) zeros++;
        if (zeros > k) {
            if (nums[left++] == 0) zeros--;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << longestOnes({1,1,1,0,0,0,1,1,1,1,0}, 3) << "\n";
    cout << longestOnes({0,0,1,1,1,0,1,1,1,0,0,0,0,1,1,1,1}, 3) << "\n";
    return 0;
}
