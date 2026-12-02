#include <bits/stdc++.h>
using namespace std;

void dfs(int r, int c, vector<vector<int>>& vis, const vector<vector<char>>& mat) {
    vis[r][c] = 1;
    int n = (int)mat.size(), m = (int)mat[0].size();
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    for (int k = 0; k < 4; k++) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc] && mat[nr][nc] == 'O') {
            dfs(nr, nc, vis, mat);
        }
    }
}

vector<vector<char>> solveSurroundedRegions(vector<vector<char>> mat) {
    if (mat.empty() || mat[0].empty()) return mat;
    int n = (int)mat.size(), m = (int)mat[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    for (int j = 0; j < m; j++) {
        if (mat[0][j] == 'O' && !vis[0][j]) dfs(0, j, vis, mat);
        if (mat[n - 1][j] == 'O' && !vis[n - 1][j]) dfs(n - 1, j, vis, mat);
    }
    for (int i = 0; i < n; i++) {
        if (mat[i][0] == 'O' && !vis[i][0]) dfs(i, 0, vis, mat);
        if (mat[i][m - 1] == 'O' && !vis[i][m - 1]) dfs(i, m - 1, vis, mat);
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (mat[i][j] == 'O' && !vis[i][j]) mat[i][j] = 'X';
        }
    }
    return mat;
}

int main() {
    auto ans = solveSurroundedRegions({
        {'X','X','X','X'},
        {'X','O','X','X'},
        {'X','O','O','X'},
        {'X','O','X','X'},
        {'X','X','O','O'}
    });
    for (const auto& row : ans) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\n";
    }
    return 0;
}
