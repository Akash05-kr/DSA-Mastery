#include <bits/stdc++.h>
using namespace std;

vector<int> subsetSumsBitmask(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> sums;
    sums.reserve(1 << n);
    for (int mask = 0; mask < (1 << n); mask++) {
        int s = 0;
        for (int i = 0; i < n; i++) if (mask & (1 << i)) s += arr[i];
        sums.push_back(s);
    }
    sort(sums.begin(), sums.end());
    return sums;
}

int main() {
    for (int x : subsetSumsBitmask({5, 2, 1})) cout << x << " ";
    cout << "\n";
    return 0;
}
