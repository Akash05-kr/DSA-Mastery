#include <bits/stdc++.h>
using namespace std;

bool isArmstrong(int n) {
    if (n < 0) return false;
    int digits = 0;
    for (int t = n; t > 0; t /= 10) digits++;  // exponent = number of digits
    if (n == 0) digits = 1;  // 0 = 0^1, an Armstrong number
    long long sum = 0;
    for (int t = n; t > 0; t /= 10) {
        int d = t % 10;  // current digit
        long long p = 1;
        for (int k = 0; k < digits; k++) p *= d;  // integer d^digits, no floating point
        sum += p;
    }
    return sum == n;  // for n == 0 the loop skips, sum = 0
}

int main() {
    int tests[] = {153, 370, 371, 407, 123, 0, 9, 10, 9474, 548834, 9926315, 1634};
    for (int n : tests) cout << n << " " << isArmstrong(n) << "\n";
    cout << "Armstrong numbers below 1000:";
    for (int i = 0; i < 1000; i++) if (isArmstrong(i)) cout << " " << i;
    cout << "\n";
    return 0;
}
