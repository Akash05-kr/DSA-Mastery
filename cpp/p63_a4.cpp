#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> repMissXor(const vector<int>& a) {
    int n = (int)a.size();
    int xorAll = 0;
    for (int x : a) xorAll ^= x;
    for (int i = 1; i <= n; i++) xorAll ^= i;  // everything cancels except R ^ M
    int bit = xorAll & -xorAll;  // lowest set bit: R and M differ here
    int x = 0, y = 0;  // two groups: bit set / bit clear
    for (int v : a) { if (v & bit) x ^= v; else y ^= v; }
    for (int i = 1; i <= n; i++) { if (i & bit) x ^= i; else y ^= i; }
    int occurrences = (int)count(a.begin(), a.end(), x);  // which of x, y is the repeating one?
    return occurrences == 2 ? make_pair(x, y) : make_pair(y, x);
}

int main() {
    vector<vector<int>> tests = {{3, 1, 2, 5, 4, 6, 7, 5}, {1, 1}, {2, 2}, {1, 2, 2, 4}, {4, 3, 6, 2, 1, 1}, {5, 3, 1, 4, 4}, {2, 3, 3, 1}};
    for (const auto& a : tests) {
        auto [rep, miss] = repMissXor(a);
        cout << show(a) << " -> repeating " << rep << ", missing " << miss << "\n";
    }
    int n = 1000000;  // large input: 777 appears twice, 500000 is missing
    vector<int> big(n);
    for (int i = 0; i < n; i++) big[i] = i + 1;
    big[500000 - 1] = 777;
    auto [rep, miss] = repMissXor(big);
    cout << "n = 1000000 (777 repeated, 500000 missing) -> repeating " << rep << ", missing " << miss << "\n";
    return 0;
}
