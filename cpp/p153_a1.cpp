#include <bits/stdc++.h>
using namespace std;

double myPowBrute(double x, int n) {
    if (n == 0) return 1.0;
    long long exp = n;
    if (exp < 0) { x = 1.0 / x; exp = -exp; }
    double ans = 1.0;
    for (long long i = 0; i < exp; i++) ans *= x;
    return ans;
}

int main() {
    cout << myPowBrute(2.0, 10) << "\n";
    cout << myPowBrute(2.0, -2) << "\n";
    return 0;
}
