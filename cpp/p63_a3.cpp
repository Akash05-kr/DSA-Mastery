#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// exact while n*(n+1)*(2n+1) fits in 64 bits (n <= about 1.66 million)
pair<int, int> repMissMath(const vector<int>& a) {
    long long n = (long long)a.size();
    long long SN  = n * (n + 1) / 2;  // 1 + 2 + ... + n
    long long S2N = n * (n + 1) * (2 * n + 1) / 6;  // 1^2 + 2^2 + ... + n^2
    long long S = 0, S2 = 0;
    for (int x : a) { S += x; S2 += (long long)x * x; }
    long long val1 = S - SN;  // R - M
    // (R^2 - M^2) / (R - M) = R + M   (val1 != 0 for valid input)
    long long val2 = (S2 - S2N) / val1;
    long long repeating = (val1 + val2) / 2;
    long long missing = repeating - val1;
    return {(int)repeating, (int)missing};
}

int main() {
    vector<vector<int>> tests = {{3, 1, 2, 5, 4, 6, 7, 5}, {1, 1}, {2, 2}, {1, 2, 2, 4}, {4, 3, 6, 2, 1, 1}, {5, 3, 1, 4, 4}, {2, 3, 3, 1}};
    for (const auto& a : tests) {
        auto [rep, miss] = repMissMath(a);
        cout << show(a) << " -> repeating " << rep << ", missing " << miss << "\n";
    }
    int n = 1000000;  // large input: 777 appears twice, 500000 is missing
    vector<int> big(n);
    for (int i = 0; i < n; i++) big[i] = i + 1;
    big[500000 - 1] = 777;
    auto [rep, miss] = repMissMath(big);
    cout << "n = 1000000 (777 repeated, 500000 missing) -> repeating " << rep << ", missing " << miss << "\n";
    return 0;
}
