#include <bits/stdc++.h>
using namespace std;

long long fibMemo(int n, vector<long long>& dp) {
    if (n <= 1) return n;  // base cases
    if (dp[n] != -1) return dp[n];  // already computed: reuse it
    return dp[n] = fibMemo(n - 1, dp) + fibMemo(n - 2, dp);  // compute once, remember
}

int main() {
    for (int n : {0, 1, 6, 50, 90}) {
        vector<long long> dp(n + 1, -1);  // -1 = "not computed yet"
        cout << "fib(" << n << ") = " << fibMemo(n, dp) << "\n";
    }
    return 0;
}
