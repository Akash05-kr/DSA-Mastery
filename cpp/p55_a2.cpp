#include <bits/stdc++.h>
using namespace std;


vector<long long> pascalRow(int N) {  // row N (1-indexed) has N entries: C(N-1, 0..N-1)
    vector<long long> row;
    if (N <= 0) return row;
    long long val = 1;
    row.push_back(val);
    for (int k = 1; k < N; k++) {
        // C(n,k) = C(n,k-1) * (n-k+1) / k with n = N-1; multiply first, then divide
        val = val * (N - k) / k;
        row.push_back(val);
    }
    return row;
}

int main() {
    for (int N : {1, 5, 10}) {
        auto r = pascalRow(N);
        cout << "row " << N << ": [";
        for (size_t i = 0; i < r.size(); i++) cout << (i ? ", " : "") << r[i];
        cout << "]\n";
    }
    auto r = pascalRow(62);  // the largest N for which val * (N - k) fits in 64 bits
    long long sum = 0;
    for (long long v : r) sum += v;
    cout << "row 62: first entries [" << r[0] << ", " << r[1] << ", " << r[2] << ", " << r[3] << "], sum = " << sum
         << ", middle = " << r[30] << "\n";
    return 0;
}
