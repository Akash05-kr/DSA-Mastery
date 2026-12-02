#include <bits/stdc++.h>
using namespace std;

// Counts decimal digits of n. Works for 0 and negative numbers.
int countDigits(int n) {
    if (n == 0) return 1;  // the loop would return 0 for n == 0, but 0 has one digit
    int count = 0;
    while (n != 0) {  // stop when no digits remain
        count++;  // we are about to remove one digit
        n /= 10;  // truncates toward zero, so negatives also reach 0
    }
    return count;
}

int main() {
    int tests[] = {12345, 0, 7, -987, INT_MIN};
    for (int n : tests) cout << n << " -> " << countDigits(n) << "\n";
    return 0;
}
