#include <bits/stdc++.h>
using namespace std;

int sumSubarrayMinsBrute(const vector<int>& arr) {
    int n = (int)arr.size(), mod = 1000000007;
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        int mini = arr[i];
        for (int j = i; j < n; j++) {
            mini = min(mini, arr[j]);
            sum = (sum + mini) % mod;
        }
    }
    return (int)sum;
}

int main() {
    cout << sumSubarrayMinsBrute({3, 1, 2, 5}) << "\n";
    return 0;
}
