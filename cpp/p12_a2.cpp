#include <bits/stdc++.h>
using namespace std;

long long sumLoop(long long n) {
    long long sum = 0;
    for (long long i = 1; i <= n; i++) sum += i;  // running total, no recursion
    return sum;
}

int main() {
    for (long long n : {5LL, 0LL, 100LL, 10000LL, 100000LL}) cout << n << " -> " << sumLoop(n) << "\n";
    return 0;
}
