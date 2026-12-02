#include <bits/stdc++.h>
using namespace std;

bool isPalindromeHalf(int n) {
    if (n < 0 || (n % 10 == 0 && n != 0)) return false;  // leading zero impossible
    int half = 0;  // reversed right half
    while (n > half) {  // stop once the halves meet or cross
        half = half * 10 + n % 10;  // move last digit of n onto half
        n /= 10;
    }
    return n == half || n == half / 10; // even length || odd length (drop middle digit)
}

int main() {
    int tests[] = {121, -121, 10, 0, 1221, 123, INT_MAX, 1000000001};
    for (int n : tests) cout << n << " " << isPalindromeHalf(n) << "\n";
    return 0;
}
