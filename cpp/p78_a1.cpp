#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int singleNeighbours(const vector<int>& a) {
    int n = (int)a.size();
    if (n == 1) return a[0];
    if (a[0] != a[1]) return a[0];  // the first element is the single one
    if (a[n - 1] != a[n - 2]) return a[n - 1];  // the last element is the single one
    for (int i = 1; i < n - 1; i++)
        if (a[i] != a[i - 1] && a[i] != a[i + 1]) return a[i];
    return -1;  // impossible for valid input
}

int main() {
    vector<vector<int>> tests = {{1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6}, {1, 1, 3, 5, 5}, {7}, {1, 2, 2}, {1, 1, 2}, {1, 1, 2, 2, 3}, {0, 1, 1, 2, 2},
                                 {1, 1, 2, 3, 3}, {-3, -3, -1, 0, 0}};
    for (const auto& a : tests) cout << show(a) << " -> " << singleNeighbours(a) << "\n";
    return 0;
}
