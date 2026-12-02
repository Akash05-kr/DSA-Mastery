#include <bits/stdc++.h>
using namespace std;

bool canPartition(int n, const vector<int>& arr) {
    int totalSum = accumulate(arr.begin(), arr.end(), 0);
    if (totalSum % 2 != 0) return false;
    int target = totalSum / 2;
    vector<bool> prev(target + 1, false);
    prev[0] = true;
    if (arr[0] <= target) prev[arr[0]] = true;
    for (int i = 1; i < n; i++) {
        vector<bool> cur(target + 1, false);
        cur[0] = true;
        for (int t = 1; t <= target; t++) {
            bool notTaken = prev[t];
            bool taken = (arr[i] <= t) ? prev[t - arr[i]] : false;
            cur[t] = notTaken || taken;
        }
        prev = cur;
    }
    return prev[target];
}

int main() {
    vector<int> arr = {2, 3, 3, 3, 4, 5};
    if (canPartition(arr.size(), arr))
        cout << "The Array can be partitioned into two equal subsets\n";
    else
        cout << "The Array cannot be partitioned into two equal subsets\n";
    return 0;
}
