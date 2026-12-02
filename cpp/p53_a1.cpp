#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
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

vector<int> spiralOrder(const vector<vector<int>>& mat) {
    vector<int> ans;
    // the source reads mat[0] even for an empty matrix
    if (mat.empty() || mat[0].empty()) return ans;
    int top = 0, left = 0;
    int bottom = (int)mat.size() - 1, right = (int)mat[0].size() - 1;
    while (top <= bottom && left <= right) {
        // top row, left -> right
        for (int i = left; i <= right; i++) ans.push_back(mat[top][i]);
        top++;
        // right column, top -> bottom
        for (int i = top; i <= bottom; i++) ans.push_back(mat[i][right]);
        right--;
        if (top <= bottom) {  // a bottom row still exists
            for (int i = right; i >= left; i--) ans.push_back(mat[bottom][i]); // bottom row, right -> left
            bottom--;
        }
        if (left <= right) {  // a left column still exists
            // left column, bottom -> top
            for (int i = bottom; i >= top; i--) ans.push_back(mat[i][left]);
            left++;
        }
    }
    return ans;
}

int main() {
    vector<vector<vector<int>>> tests = {
        {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}, {13, 14, 15, 16}}, {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}},
        {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}, {10, 11, 12}}, {{1, 2, 3, 4, 5}}, {{1}, {2}, {3}, {4}, {5}}, {{1}}, {{1, 2}, {3, 4}}, {}};
    for (const auto& m : tests) cout << show(m) << " -> " << show(spiralOrder(m)) << "\n";
    return 0;
}
