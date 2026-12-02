#include <bits/stdc++.h>
using namespace std;

int divideBrute(int dividend, int divisor) {
    if (dividend == INT_MIN && divisor == -1) return INT_MAX;
    bool pos = (dividend >= 0) == (divisor >= 0);
    long long n = llabs((long long)dividend);
    long long d = llabs((long long)divisor);
    long long ans = 0, sum = 0;
    while (sum + d <= n) { sum += d; ans++; }
    if (ans > INT_MAX) return pos ? INT_MAX : INT_MIN;
    return (int)(pos ? ans : -ans);
}

int main() {
    cout << divideBrute(10, 3) << "\n";
    cout << divideBrute(7, -3) << "\n";
    return 0;
}
