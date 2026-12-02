#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int singleBrute(const vector<int>& a) {
    int n = (int)a.size();
    for (int i = 0; i < n; i++) {
        int cnt = 0;
        for (int j = 0; j < n; j++)
            if (a[j] == a[i]) cnt++;  // count a[i] by linear search
        if (cnt == 1) return a[i];
    }
    return -1;  // not reached for valid input
}

int main() {
    vector<vector<int>> tests = {{4, 1, 2, 1, 2}, {7}, {2, 2, 1}, {0, 3, 0}, {1, 1, 2, 3, 3}, {-3, 5, -3}, {-1, -1, -2}};
    for (const auto& a : tests) cout << show(a) << " -> " << singleBrute(a) << "\n";
    return 0;
}
