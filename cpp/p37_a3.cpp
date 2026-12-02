#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int missingSum(const vector<int>& a, int N) {
    // cast BEFORE multiplying: N*(N+1) overflows int for N > 46340
    long long expected = (long long)N * (N + 1) / 2;
    long long actual = 0;
    for (int x : a) actual += x;
    return (int)(expected - actual);
}

int main() {
    vector<pair<int, vector<int>>> tests = {{5, {1, 2, 4, 5}}, {1, {}}, {2, {2}}, {2, {1}},
        {10, {1, 2, 3, 4, 5, 6, 7, 8, 9}}, {10, {2, 3, 4, 5, 6, 7, 8, 9, 10}}, {6, {3, 1, 6, 5, 2}}};
    for (const auto& [N, a] : tests)
        cout << "N = " << N << ", " << show(a) << " -> " << missingSum(a, N) << "\n";
    int N = 100000;  // large input: the sum formula needs long long here
    vector<int> big;
    for (int i = 1; i <= N; i++) if (i != 777) big.push_back(i);
    cout << "N = 100000, missing 777 -> " << missingSum(big, N) << "\n";
    return 0;
}
