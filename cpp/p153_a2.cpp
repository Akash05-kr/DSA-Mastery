#include <bits/stdc++.h>
using namespace std;

double fastPow(double x, long long n) {
    if (n == 0) return 1.0;
    double half = fastPow(x, n / 2);
    if (n % 2 == 0) return half * half;
    return half * half * x;
}

double myPow(double x, int n) {
    long long exp = n;
    if (exp < 0) return 1.0 / fastPow(x, -exp);
    return fastPow(x, exp);
}

int main() {
    cout << myPow(2.0, 10) << "\n";
    cout << myPow(2.0, -2) << "\n";
    cout << myPow(1.0, INT_MIN) << "\n";
    return 0;
}
