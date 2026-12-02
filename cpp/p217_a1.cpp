#include <bits/stdc++.h>
using namespace std;

long long subArrayRangesBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        int mn = arr[i], mx = arr[i];
        for (int j = i; j < n; j++) {
            mn = min(mn, arr[j]);
            mx = max(mx, arr[j]);
            sum += (long long)mx - mn;
        }
    }
    return sum;
}

int main() {
    cout << subArrayRangesBrute({1, 2, 3}) << "\n";
    return 0;
}
