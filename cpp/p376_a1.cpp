#include <bits/stdc++.h>
using namespace std;

long long solveRange(const vector<int>& arr, int l, int r) {
    long long prev = arr[l], prev2 = 0;
    for (int i = l + 1; i <= r; i++) {
        long long pick = arr[i] + prev2;
        long long nonPick = prev;
        long long cur = max(pick, nonPick);
        prev2 = prev;
        prev = cur;
    }
    return prev;
}

long long robStreet(int n, const vector<int>& arr) {
    if (n == 0) return 0;
    if (n == 1) return arr[0];
    return max(solveRange(arr, 1, n - 1), solveRange(arr, 0, n - 2));
}

int main() {
    vector<int> arr{1, 5, 1, 2, 6};
    cout << robStreet(arr.size(), arr) << "\n";
    return 0;
}
