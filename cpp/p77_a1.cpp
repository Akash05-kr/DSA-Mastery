#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int rotationsBrute(const vector<int>& a) {
    int n = (int)a.size(), minIdx = 0;
    for (int i = 1; i < n; i++)
        if (a[i] < a[minIdx]) minIdx = i;  // remember where the smallest value is
    return minIdx;  // 0 for empty or single-element input
}

int main() {
    vector<vector<int>> tests = {{4, 5, 6, 7, 0, 1, 2, 3}, {3, 4, 5, 1, 2}, {1, 2, 3, 4, 5}, {2, 1}, {1}, {}, {5, 1, 2, 3, 4}, {2, 3, 4, 5, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << rotationsBrute(a) << "\n";
    return 0;
}
