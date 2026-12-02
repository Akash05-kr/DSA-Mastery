#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int lastOccurrenceLinear(const vector<int>& v, int key) {
    for (int i = (int)v.size() - 1; i >= 0; i--)
        if (v[i] == key) return i;  // first hit from the right = last occurrence
    return -1;
}

int main() {
    vector<int> base = {3, 4, 13, 13, 13, 20, 40};
    vector<pair<vector<int>, int>> tests = {{base, 13}, {base, 60}, {base, 3}, {base, 40}, {{}, 5}, {{5, 5, 5}, 5}, {{1, 2, 3}, 2}, {{1, 2, 2}, 2}};
    for (const auto& [a, k] : tests) cout << show(a) << ", key " << k << " -> " << lastOccurrenceLinear(a, k) << "\n";
    return 0;
}
