#include <bits/stdc++.h>
using namespace std;

void dfs(int row, int col, vector<vector<int>>& ans, const vector<vector<int>>& image,
         int newColor, const int delRow[], const int delCol[], int iniColor) {
    ans[row][col] = newColor;
    int n = (int)image.size(), m = (int)image[0].size();
    for (int i = 0; i < 4; i++) {
        int nrow = row + delRow[i], ncol = col + delCol[i];
        if (nrow >= 0 && nrow < n && ncol >= 0 && ncol < m &&
            image[nrow][ncol] == iniColor && ans[nrow][ncol] != newColor) {
            dfs(nrow, ncol, ans, image, newColor, delRow, delCol, iniColor);
        }
    }
}

vector<vector<int>> floodFill(const vector<vector<int>>& image, int sr, int sc, int newColor) {
    int iniColor = image[sr][sc];
    vector<vector<int>> ans = image;
    if (iniColor == newColor) return ans;
    int delRow[4] = {-1, 0, 1, 0}, delCol[4] = {0, 1, 0, -1};
    dfs(sr, sc, ans, image, newColor, delRow, delCol, iniColor);
    return ans;
}

int main() {
    auto res = floodFill({{1,1,1},{1,1,0},{1,0,1}}, 1, 1, 2);
    for (const auto& row : res) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\n";
    }
    return 0;
}
