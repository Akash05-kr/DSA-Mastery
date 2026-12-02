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

void setZeroesMarkers(vector<vector<int>>& m) {
    int n = (int)m.size();
    if (n == 0) return;
    int cols = (int)m[0].size();
    vector<int> row(n, 0), col(cols, 0);  // vectors replace the non-standard VLAs of the source
    for (int i = 0; i < n; i++)
        for (int j = 0; j < cols; j++)
            if (m[i][j] == 0) { row[i] = 1; col[j] = 1; }  // remember the ORIGINAL zeros
    for (int i = 0; i < n; i++)
        for (int j = 0; j < cols; j++)
            if (row[i] || col[j]) m[i][j] = 0;
}

int main() {
    vector<vector<vector<int>>> tests = {{{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}, {{0, 1, 2, 0}, {3, 4, 5, 2}, {1, 3, 1, 5}}, {{1, 2}, {3, 4}}, {{0}}, {{1, 0, 3}},
        {{1}, {0}, {3}}, {{0, 2}, {3, 4}}, {}, {{1, 2, 3}, {4, 5, 6}}, {{1, -1}, {0, 1}}}};
    for (auto m : tests) {
        string before = show(m);
        setZeroesMarkers(m);
        cout << before << " -> " << show(m) << "\n";
    }
    return 0;
}
