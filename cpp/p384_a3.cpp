#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool subsetSumToK(int n, int k, const vector<int>& arr) {
        vector<bool> prev(k + 1, false);
        prev[0] = true;
        if (arr[0] <= k) prev[arr[0]] = true;
        for (int i = 1; i < n; i++) {
            vector<bool> cur(k + 1, false);
            cur[0] = true;
            for (int target = 1; target <= k; target++) {
                bool notTaken = prev[target];
                bool taken = (arr[i] <= target) ? prev[target - arr[i]] : false;
                cur[target] = notTaken || taken;
            }
            prev = cur;
        }
        return prev[k];
    }
};

int main() {
    vector<int> arr = {1, 2, 3, 4};
    Solution sol;
    cout << sol.subsetSumToK(arr.size(), 4, arr) << "\n";
    return 0;
}
