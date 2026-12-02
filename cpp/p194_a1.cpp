#include <bits/stdc++.h>
using namespace std;

double powerRec(double x, long long n) {
    if (n == 0) return 1.0;
    if (n == 1) return x;
    if (n % 2 == 0) return powerRec(x * x, n / 2);
    return x * powerRec(x, n - 1);
}

double myPowRec(double x, int n) {
    long long exp = n;
    if (exp < 0) return 1.0 / powerRec(x, -exp);
    return powerRec(x, exp);
}

int main() {
    cout << myPowRec(2.0, 10) << "\n";
    cout << myPowRec(2.0, -2) << "\n";
    return 0;
}
