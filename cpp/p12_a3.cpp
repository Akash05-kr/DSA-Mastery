#include <bits/stdc++.h>
using namespace std;

long long sumFormula(long long n) {
    return n * (n + 1) / 2;  // n*(n+1) is always even, so the division is exact
}

int main() {
    for (long long n : {5LL, 0LL, 100LL, 10000LL, 100000LL, 2000000000LL})
        cout << n << " -> " << sumFormula(n) << "\n";
    return 0;
}
