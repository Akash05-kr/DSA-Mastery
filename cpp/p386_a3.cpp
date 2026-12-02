#include <bits/stdc++.h>
using namespace std;

int minSubsetSumDifference(const vector<int>& arr, int n) {
    int totSum = accumulate(arr.begin(), arr.end(), 0);
    vector<bool> prev(totSum + 1, false);
    prev[0] = true;
    if (arr[0] <= totSum) prev[arr[0]] = true;
    for (int i = 1; i < n; i++) {
        vector<bool> cur(totSum + 1, false);
        cur[0] = true;
        for (int s = 1; s <= totSum; s++) {
            bool notTaken = prev[s];
            bool taken = (arr[i] <= s) ? prev[s - arr[i]] : false;
            cur[s] = notTaken || taken;
        }
        prev = cur;
    }
    int mini = INT_MAX;
    for (int s = 0; s <= totSum / 2; s++) {
        if (prev[s]) mini = min(mini, totSum - 2 * s);
    }
    return mini;
}

int main() {
    vector<int> arr = {1, 2, 3, 4};
    cout << minSubsetSumDifference(arr, arr.size()) << "\n";
    return 0;
}
