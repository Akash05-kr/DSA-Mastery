#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int missingXor(const vector<int>& a, int N) {
    int x1 = 0, x2 = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        x2 ^= a[i];  // XOR of the array elements
        x1 ^= (i + 1);  // XOR of 1..N-1
    }
    x1 ^= N;  // finish with N: x1 is now XOR of 1..N
    return x1 ^ x2;  // every present number cancels, the missing one remains
}

int main() {
    vector<pair<int, vector<int>>> tests = {{5, {1, 2, 4, 5}}, {1, {}}, {2, {2}}, {2, {1}},
        {10, {1, 2, 3, 4, 5, 6, 7, 8, 9}}, {10, {2, 3, 4, 5, 6, 7, 8, 9, 10}}, {6, {3, 1, 6, 5, 2}}};
    for (const auto& [N, a] : tests)
        cout << "N = " << N << ", " << show(a) << " -> " << missingXor(a, N) << "\n";
    int N = 100000;  // large input: the sum formula needs long long here
    vector<int> big;
    for (int i = 1; i <= N; i++) if (i != 777) big.push_back(i);
    cout << "N = 100000, missing 777 -> " << missingXor(big, N) << "\n";
    return 0;
}
