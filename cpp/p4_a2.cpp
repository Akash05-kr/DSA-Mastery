#include <bits/stdc++.h>
using namespace std;

// Named gcdEuclid to avoid clashing with std::gcd (C++17, <numeric>).
long long gcdEuclid(long long a, long long b) {
    a = llabs(a); b = llabs(b);
    while (b != 0) {
        long long r = a % b;  // remainder is always < b, so the pair shrinks fast
        a = b;
        b = r;
    }
    return a;  // gcd(a, 0) = a
}

int main() {
    vector<pair<long long, long long>> tests = {{12, 18}, {0, 5}, {17, 13}, {-12, 18}, {100, 75},
        {7, 0}, {0, 0}, {1000000007LL, 998244353LL}, {832040, 514229}, {1071, 462}};
    for (auto [a, b] : tests) {
        long long g = gcdEuclid(a, b);
        cout << a << " " << b << " -> " << g << (g == std::gcd(a, b) ? "" : "  MISMATCH") << "\n";
    }
    return 0;
}
