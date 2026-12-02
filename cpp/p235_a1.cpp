#include <bits/stdc++.h>
using namespace std;

int subarraysKDistinctBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size(), cnt = 0;
    for (int i = 0; i < n; i++) {
        unordered_map<int, int> freq;
        for (int j = i; j < n; j++) {
            freq[nums[j]]++;
            if ((int)freq.size() == k) cnt++;
            if ((int)freq.size() > k) break;
        }
    }
    return cnt;
}

int main() {
    cout << subarraysKDistinctBrute({1, 2, 1, 2, 3}, 2) << "\n";
    return 0;
}
