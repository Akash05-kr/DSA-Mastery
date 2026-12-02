#include <bits/stdc++.h>
using namespace std;

long countWaysToMakeChange(const vector<int>& arr, int n, int T) {
    vector<long> prev(T + 1, 0);
    for (int i = 0; i <= T; i++) if (i % arr[0] == 0) prev[i] = 1;
    for (int ind = 1; ind < n; ind++) {
        vector<long> cur(T + 1, 0);
        for (int target = 0; target <= T; target++) {
            long notTaken = prev[target];
            long taken = (arr[ind] <= target) ? cur[target - arr[ind]] : 0;
            cur[target] = notTaken + taken;
        }
        prev = cur;
    }
    return prev[T];
}

int main() {
    vector<int> arr = {1, 2, 3};
    cout << countWaysToMakeChange(arr, arr.size(), 4) << "\n";
    return 0;
}
