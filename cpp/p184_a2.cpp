#include <bits/stdc++.h>
using namespace std;

int divideBitShift(int dividend, int divisor) {
    if (dividend == INT_MIN && divisor == -1) return INT_MAX;
    bool pos = (dividend >= 0) == (divisor >= 0);
    long long n = llabs((long long)dividend);
    long long d = llabs((long long)divisor);
    long long ans = 0;
    while (n >= d) {
        int shift = 0;
        while ((d << (shift + 1)) <= n) shift++;
        ans += (1LL << shift);
        n -= (d << shift);
    }
    if (ans > INT_MAX) return pos ? INT_MAX : INT_MIN;
    return (int)(pos ? ans : -ans);
}

int main() {
    cout << divideBitShift(10, 3) << "\n";
    cout << divideBitShift(7, -3) << "\n";
    cout << divideBitShift(INT_MIN, -1) << "\n";
    cout << divideBitShift(INT_MIN, 1) << "\n";
    return 0;
}
