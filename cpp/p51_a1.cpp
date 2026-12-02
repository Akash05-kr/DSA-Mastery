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

void setZeroesSentinel(vector<vector<int>>& m) {  // WRONG if the matrix may already contain -1
    int n = (int)m.size();
    if (n == 0) return;
    int cols = (int)m[0].size();
    for (int i = 0; i < n; i++)
        for (int j = 0; j < cols; j++)
            if (m[i][j] == 0) {
                // mark the row
                for (int jj = 0; jj < cols; jj++) if (m[i][jj] != 0) m[i][jj] = -1;
                // mark the column
                for (int ii = 0; ii < n; ii++)    if (m[ii][j] != 0) m[ii][j] = -1;
            }
    for (int i = 0; i < n; i++)
        for (int j = 0; j < cols; j++)
            if (m[i][j] == -1) m[i][j] = 0;  // the sentinel becomes 0
}

int main() {
    vector<vector<vector<int>>> tests = {{{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}, {{0, 1, 2, 0}, {3, 4, 5, 2}, {1, 3, 1, 5}}, {{1, 2}, {3, 4}}, {{0}}, {{1, 0, 3}},
        {{1}, {0}, {3}}, {{0, 2}, {3, 4}}, {}, {{1, 2, 3}, {4, 5, 6}}}};
    for (auto m : tests) {
        string before = show(m);
        setZeroesSentinel(m);
        cout << before << " -> " << show(m) << "\n";
    }
    vector<vector<int>> clash = {{1, -1}, {0, 1}};  // a genuine -1 in the input
    string before = show(clash);
    setZeroesSentinel(clash);
    cout << "sentinel clash demo: " << before << " -> " << show(clash) << "   (WRONG, the true answer is [0, -1] | [0, 0])\n";
    return 0;
}
