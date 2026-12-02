#include <bits/stdc++.h>
using namespace std;

vector<long long> divisors(long long n) {
    vector<long long> small, large;
    for (long long i = 1; i * i <= n; i++) {  // long long: i*i must not overflow
        if (n % i == 0) {
            small.push_back(i);  // divisor <= sqrt(n), found in ascending order
            // its partner; skip if i == n/i (perfect square)
            if (i != n / i) large.push_back(n / i);
        }
    }
    reverse(large.begin(), large.end());  // partners were found in descending order
    small.insert(small.end(), large.begin(), large.end());
    return small;  // ascending
}

int main() {
    for (long long n : {12LL, 36LL, 1LL, 13LL, 360LL, 2147483647LL}) {
        cout << n << ":";
        for (long long d : divisors(n)) cout << " " << d;
        cout << "\n";
    }
    return 0;
}
