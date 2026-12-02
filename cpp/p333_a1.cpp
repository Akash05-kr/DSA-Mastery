#include <bits/stdc++.h>
using namespace std;

int numberOfEnclaves(const vector<vector<int>>& grid) {
    if (grid.empty() || grid[0].empty()) return 0;
    int n = (int)grid.size(), m = (int)grid[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    queue<pair<int, int>> q;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if ((i == 0 || j == 0 || i == n - 1 || j == m - 1) && grid[i][j] == 1) {
                vis[i][j] = 1;
                q.push({i, j});
            }
        }
    }
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc] && grid[nr][nc] == 1) {
                vis[nr][nc] = 1;
                q.push({nr, nc});
            }
        }
    }
    int cnt = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == 1 && !vis[i][j]) cnt++;
        }
    }
    return cnt;
}

int main() {
    cout << numberOfEnclaves({{0,0,0,0},{1,0,1,0},{0,1,1,0},{0,0,0,0}}) << "\n";
    return 0;
}
