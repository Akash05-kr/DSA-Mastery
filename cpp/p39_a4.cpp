#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int singleXor(const vector<int>& a) {
    int xorr = 0;
    for (int x : a) xorr ^= x;  // a ^ a = 0, a ^ 0 = a: pairs vanish
    return xorr;
}

int main() {
    vector<vector<int>> tests = {{4, 1, 2, 1, 2}, {7}, {2, 2, 1}, {0, 3, 0}, {1, 1, 2, 3, 3}, {-3, 5, -3}, {-1, -1, -2}};
    for (const auto& a : tests) cout << show(a) << " -> " << singleXor(a) << "\n";
    return 0;
}
