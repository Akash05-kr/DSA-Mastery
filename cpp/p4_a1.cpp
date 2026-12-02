#include <bits/stdc++.h>
using namespace std;

long long gcdBrute(long long a, long long b) {
    a = llabs(a); b = llabs(b);
    if (a == 0 || b == 0) return a + b;  // gcd(0, x) = x
    long long g = min(a, b);  // the gcd can never exceed the smaller number
    while (a % g != 0 || b % g != 0) g--; // 1 divides everything, so this terminates
    return g;
}

int main() {
    vector<pair<long long, long long>> tests = {{12, 18}, {0, 5}, {17, 13}, {-12, 18}, {100, 75}};
    for (auto [a, b] : tests) cout << a << " " << b << " -> " << gcdBrute(a, b) << "\n";
    return 0;
}
