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

// named rotateImage to avoid confusion with std::rotate
void rotateImage(vector<vector<int>>& m) {
    int n = (int)m.size();
    for (int i = 0; i < n; i++)  // 1) transpose: mirror along the main diagonal
        for (int j = 0; j < i; j++)
            swap(m[i][j], m[j][i]);
    for (int i = 0; i < n; i++)  // 2) reverse each row: mirror left-right
        reverse(m[i].begin(), m[i].end());
}

int main() {
    vector<vector<vector<int>>> tests = {{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, {{1}}, {{1, 2}, {3, 4}},
        {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}, {13, 14, 15, 16}}, {}};
    for (auto m : tests) {
        string before = show(m);
        rotateImage(m);
        cout << before << " -> " << show(m) << "\n";
    }
    return 0;
}
