#include <bits/stdc++.h>
using namespace std;

long long polynomialHash(const string& s, long long p = 31, long long m = 1000000009LL) {
    long long hashVal = 0, pPow = 1;
    for (char c : s) {
        long long val = (c - 'a' + 1);
        hashVal = (hashVal + val * pPow) % m;
        pPow = (pPow * p) % m;
    }
    return hashVal;
}

int main() {
    cout << "hash(abc) = " << polynomialHash("abc") << "\n";
    cout << "hash(abd) = " << polynomialHash("abd") << "\n";
    return 0;
}
