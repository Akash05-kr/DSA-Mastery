#include <bits/stdc++.h>
using namespace std;

int longestOnesWhile(const vector<int>& nums, int k) {
    int left = 0, zeros = 0, maxLen = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (nums[right] == 0) zeros++;
        while (zeros > k) {
            if (nums[left++] == 0) zeros--;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << longestOnesWhile({1,1,1,0,0,0,1,1,1,1,0}, 3) << "\n";
    return 0;
}
