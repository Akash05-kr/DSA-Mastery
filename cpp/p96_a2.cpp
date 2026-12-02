#include <bits/stdc++.h>
using namespace std;

bool searchMatrixStaircase(const vector<vector<int>>& mat, int target) {
    if (mat.empty() || mat[0].empty()) return false;
    int n = (int)mat.size(), m = (int)mat[0].size();
    int row = 0, col = m - 1;
    while (row < n && col >= 0) {
        if (mat[row][col] == target) return true;
        if (mat[row][col] > target) col--;
        else row++;
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 4, 7, 11}, {2, 5, 8, 12}, {3, 6, 9, 16}, {10, 13, 14, 17}};
    cout << searchMatrixStaircase(m, 9) << " " << searchMatrixStaircase(m, 15) << "\n";
    return 0;
}
