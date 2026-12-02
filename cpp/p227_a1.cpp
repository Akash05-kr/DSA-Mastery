#include <bits/stdc++.h>
using namespace std;

int longestOnesBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size(), maxLen = 0;
    for (int i = 0; i < n; i++) {
        int zeros = 0;
        for (int j = i; j < n; j++) {
            if (nums[j] == 0) zeros++;
            if (zeros > k) break;
            maxLen = max(maxLen, j - i + 1);
        }
    }
    return maxLen;
}

int main() {
    cout << longestOnesBrute({1,1,1,0,0,0,1,1,1,1,0}, 3) << "\n";
    return 0;
}
