#include <bits/stdc++.h>
using namespace std;

bool isPrimeBrute(long long n) {
    if (n <= 1) return false;
    for (long long i = 2; i < n; i++)
        if (n % i == 0) return false;  // found a divisor other than 1 and n
    return true;
}

int main() {
    long long tests[] = {7, 1, 0, -5, 2, 97, 100, 561};
    for (long long n : tests) cout << n << " " << isPrimeBrute(n) << "\n";
    return 0;
}
