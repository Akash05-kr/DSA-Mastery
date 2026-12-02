#include <bits/stdc++.h>
using namespace std;

bool isPrime(long long n) {
    if (n <= 1) return false;  // 0, 1 and negatives are not prime
    for (long long i = 2; i * i <= n; i++) {  // long long avoids i*i overflow near INT_MAX
        if (n % i == 0) return false;  // a divisor <= sqrt(n) exists
    }
    return true;
}

int main() {
    long long tests[] = {7, 1, 0, -5, 2, 97, 100, 2147483647LL, 1000000007LL, 561};
    for (long long n : tests) cout << n << " " << isPrime(n) << "\n";
    return 0;
}
