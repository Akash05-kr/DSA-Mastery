#include <bits/stdc++.h>
using namespace std;

string show(const vector<vector<int>>& m) {
    if (m.empty()) return "(empty)";
    string s;
    for (size_t i = 0; i < m.size(); i++) {
        s += (i ? " | " : "") + string("[");
        for (size_t j = 0; j < m[i].size(); j++) s += (j ? ", " : "") + to_string(m[i][j]);
        s += "]";
    }
    return s;
}

vector<vector<int>> rotateExtra(const vector<vector<int>>& m) {
    int n = (int)m.size();
    vector<vector<int>> rotated(n, vector<int>(n, 0));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            rotated[j][n - 1 - i] = m[i][j];  // row i becomes column n-1-i
    return rotated;
}

int main() {
    vector<vector<vector<int>>> tests = {{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, {{1}}, {{1, 2}, {3, 4}},
        {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}, {13, 14, 15, 16}}, {}};
    for (auto m : tests) {
        string before = show(m);
        m = rotateExtra(m);
        cout << before << " -> " << show(m) << "\n";
    }
    return 0;
}
