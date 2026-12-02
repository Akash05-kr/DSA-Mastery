#include <bits/stdc++.h>
using namespace std;

bool isPalindrome(int n) {
    if (n < 0) return false;  // negative numbers are never palindromes
    long long original = n, rev = 0;  // long long: the reverse may not fit in int
    long long x = n;
    while (x != 0) {
        rev = rev * 10 + x % 10;  // append the last digit
        x /= 10;
    }
    return rev == original;
}

int main() {
    int tests[] = {121, -121, 10, 0, 1221, 123, INT_MAX, 1000000001};
    for (int n : tests) cout << n << " " << isPalindrome(n) << "\n";
    return 0;
}
