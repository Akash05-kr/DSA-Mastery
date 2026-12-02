#include <bits/stdc++.h>
using namespace std;

void bfs(int row, int col, vector<vector<int>>& vis, const vector<vector<char>>& grid) {
    queue<pair<int, int>> q;
    q.push({row, col});
    vis[row][col] = 1;
    int n = (int)grid.size(), m = (int)grid[0].size();
    int delRow[8] = {-1, -1, -1, 0, 1, 1, 1, 0};
    int delCol[8] = {-1, 0, 1, 1, 1, 0, -1, -1};
    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        for (int i = 0; i < 8; i++) {
            int nr = r + delRow[i], nc = c + delCol[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc] && grid[nr][nc] == '1') {
                vis[nr][nc] = 1;
                q.push({nr, nc});
            }
        }
    }
}

int numIslands(const vector<vector<char>>& grid) {
    if (grid.empty() || grid[0].empty()) return 0;
    int n = (int)grid.size(), m = (int)grid[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    int count = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (!vis[i][j] && grid[i][j] == '1') {
                count++;
                bfs(i, j, vis, grid);
            }
        }
    }
    return count;
}

int main() {
    cout << numIslands({
        {'1','1','0','0','0'},
        {'1','1','0','0','0'},
        {'0','0','1','0','0'},
        {'0','0','0','1','1'}
    }) << "\n";
    return 0;
}
