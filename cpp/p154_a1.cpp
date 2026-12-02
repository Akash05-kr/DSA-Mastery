#include <bits/stdc++.h>
using namespace std;

static const long long MOD = 1000000007LL;

long long modPow(long long base, long long exp) {
    long long res = 1;
    base %= MOD;
    while (exp > 0) {
        if (exp & 1LL) res = (res * base) % MOD;
        base = (base * base) % MOD;
        exp >>= 1LL;
    }
    return res;
}

long long countGoodNumbers(long long n) {
    long long evenCount = (n + 1) / 2;
    long long oddCount = n / 2;
    return (modPow(5, evenCount) * modPow(4, oddCount)) % MOD;
}

int main() {
    cout << countGoodNumbers(1) << "\n";
    cout << countGoodNumbers(2) << "\n";
    cout << countGoodNumbers(4) << "\n";
    cout << countGoodNumbers(50) << "\n";
    return 0;
}
