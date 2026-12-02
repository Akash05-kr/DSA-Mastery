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

void setZeroes(vector<vector<int>>& m) {
    int n = (int)m.size();
    if (n == 0) return;
    int cols = (int)m[0].size();
    int col0 = 1;  // 0 means "column 0 must be zeroed" (m[0][0] cannot say it alone)
    for (int i = 0; i < n; i++)  // step 1: record zeros in the first row / column
        for (int j = 0; j < cols; j++)
            if (m[i][j] == 0) {
                m[i][0] = 0;  // mark row i
                if (j != 0) m[0][j] = 0;  // mark column j
                else col0 = 0;  // column 0 has a zero
            }
    for (int i = 1; i < n; i++)  // step 2: zero the inner cells from the markers
        for (int j = 1; j < cols; j++)
            if (m[i][0] == 0 || m[0][j] == 0) m[i][j] = 0;
    if (m[0][0] == 0)  // step 3: the first row / column LAST
        for (int j = 0; j < cols; j++) m[0][j] = 0;
    if (col0 == 0)
        for (int i = 0; i < n; i++) m[i][0] = 0;
}

int main() {
    vector<vector<vector<int>>> tests = {{{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}, {{0, 1, 2, 0}, {3, 4, 5, 2}, {1, 3, 1, 5}}, {{1, 2}, {3, 4}}, {{0}}, {{1, 0, 3}},
        {{1}, {0}, {3}}, {{0, 2}, {3, 4}}, {}, {{1, 2, 3}, {4, 5, 6}}, {{1, -1}, {0, 1}}}};
    for (auto m : tests) {
        string before = show(m);
        setZeroes(m);
        cout << before << " -> " << show(m) << "\n";
    }
    return 0;
}
