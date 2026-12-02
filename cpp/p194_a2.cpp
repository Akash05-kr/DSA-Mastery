#include <bits/stdc++.h>
using namespace std;

double myPowBitwise(double x, int n) {
    long long exp = n;
    if (exp < 0) { x = 1.0 / x; exp = -exp; }
    double ans = 1.0;
    while (exp > 0) {
        if (exp & 1LL) ans *= x;
        x *= x;
        exp >>= 1LL;
    }
    return ans;
}

int main() {
    cout << myPowBitwise(2.0, 10) << "\n";
    cout << myPowBitwise(2.0, -2) << "\n";
    cout << myPowBitwise(1.0, INT_MIN) << "\n";
    return 0;
}
