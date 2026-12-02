#include <bits/stdc++.h>
using namespace std;

vector<long long> divisorsBrute(long long n) {
    vector<long long> result;
    for (long long i = 1; i <= n; i++)
        if (n % i == 0) result.push_back(i);  // already ascending
    return result;
}

int main() {
    for (long long n : {12LL, 36LL, 1LL, 13LL, 360LL}) {
        cout << n << ":";
        for (long long d : divisorsBrute(n)) cout << " " << d;
        cout << "\n";
    }
    return 0;
}
