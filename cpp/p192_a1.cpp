#include <bits/stdc++.h>
using namespace std;

vector<int> primesInRange(const vector<vector<int>>& queries) {
    if (queries.empty()) return {};
    int maxVal = 0;
    for (const auto& q : queries) maxVal = max(maxVal, q[1]);
    vector<bool> isPrime(max(2, maxVal + 1), true);
    isPrime[0] = isPrime[1] = false;
    for (long long i = 2; i * i <= maxVal; i++) {
        if (isPrime[(size_t)i]) {
            for (long long j = i * i; j <= maxVal; j += i) {
                isPrime[(size_t)j] = false;
            }
        }
    }
    vector<int> primeCount(maxVal + 1, 0);
    for (int i = 1; i <= maxVal; i++) {
        primeCount[i] = primeCount[i - 1] + (isPrime[i] ? 1 : 0);
    }
    vector<int> res;
    res.reserve(queries.size());
    for (const auto& q : queries) {
        int L = max(0, q[0]), R = q[1];
        if (R < L) { res.push_back(0); continue; }
        res.push_back(L == 0 ? primeCount[R] : primeCount[R] - primeCount[L - 1]);
    }
    return res;
}

int main() {
    for (int x : primesInRange({{2, 5}, {4, 7}, {0, 10}})) cout << x << " ";
    cout << "\n";
    return 0;
}
