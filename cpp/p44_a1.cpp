#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int majorityBrute(const vector<int>& v) {
    int n = (int)v.size();
    for (int i = 0; i < n; i++) {
        int cnt = 0;
        for (int j = 0; j < n; j++)
            if (v[j] == v[i]) cnt++;  // count v[i] by linear search
        if (cnt > n / 2) return v[i];  // strictly more than floor(n/2)
    }
    return -1;
}

int main() {
    vector<vector<int>> tests = {{2, 2, 1, 1, 1, 2, 2}, {3, 2, 3}, {1}, {}, {1, 2, 3}, {1, 1, 2, 2}, {5, 5, 5, 5}, {-4, -4, 2}, {1, 2, 1, 2, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << majorityBrute(a) << "\n";
    return 0;
}
