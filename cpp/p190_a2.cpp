#include <bits/stdc++.h>
using namespace std;

vector<int> primeFactorsSqrt(int n) {
    vector<int> factors;
    if (n <= 1) return factors;
    while (n % 2 == 0) { factors.push_back(2); n /= 2; }
    for (long long i = 3; i * i <= n; i += 2) {
        while (n % i == 0) { factors.push_back((int)i); n /= (int)i; }
    }
    if (n > 1) factors.push_back(n);
    return factors;
}

int main() {
    auto p1 = primeFactorsSqrt(18);
    for (size_t i = 0; i < p1.size(); i++) cout << (i ? " " : "") << p1[i];
    cout << "\n";
    auto p2 = primeFactorsSqrt(25);
    for (size_t i = 0; i < p2.size(); i++) cout << (i ? " " : "") << p2[i];
    cout << "\n";
    auto p3 = primeFactorsSqrt(97);
    for (size_t i = 0; i < p3.size(); i++) cout << (i ? " " : "") << p3[i];
    cout << "\n";
    return 0;
}
