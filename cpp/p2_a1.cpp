#include <bits/stdc++.h>
using namespace std;

// Version 1: always correct for any 32-bit int input (accumulates in long long).
long long reverseNumber(int n) {
    long long rev = 0;
    long long x = n;  // widen first so INT_MIN is safe
    while (x != 0) {
        int digit = x % 10;  // last digit (negative when x is negative)
        rev = rev * 10 + digit;  // shift rev one place left, append digit
        x /= 10;  // drop the last digit
    }
    return rev;
}

// Version 2 (LeetCode "Reverse Integer"): returns 0 if the answer leaves 32-bit range.
int reverseInt32(int n) {
    int rev = 0;
    while (n != 0) {
        int digit = n % 10;
        // check BEFORE multiplying: rev * 10 + digit must stay inside [INT_MIN, INT_MAX]
        if (rev > INT_MAX / 10 || (rev == INT_MAX / 10 && digit > 7)) return 0;
        if (rev < INT_MIN / 10 || (rev == INT_MIN / 10 && digit < -8)) return 0;
        rev = rev * 10 + digit;
        n /= 10;
    }
    return rev;
}

int main() {
    int tests[] = {1234, -120, 1200, 0, 1534236469, INT_MAX, INT_MIN};
    for (int n : tests)
        cout << n << " " << reverseNumber(n) << " " << reverseInt32(n) << "\n";
    return 0;
}
