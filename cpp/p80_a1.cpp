#include <bits/stdc++.h>
using namespace std;


long long iterations = 0;

int floorSqrtLinear(int n) {
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        iterations++;
        if (1LL * i * i <= n) ans = i;  // 64-bit product: i * i may exceed INT_MAX
        else break;  // squares only grow: stop at the first failure
    }
    return ans;
}

int main() {
    vector<int> tests = {0, 1, 2, 3, 4, 8, 9, 15, 16, 28, 36, INT_MAX, 1000000000, 46340 * 46340};
    for (int n : tests) cout << "sqrt(" << n << ") -> " << floorSqrtLinear(n) << "\n";
    iterations = 0;
    floorSqrtLinear(1000000000);
    cout << "iterations of the loop for n = 1000000000: " << iterations << "\n";
    return 0;
}
