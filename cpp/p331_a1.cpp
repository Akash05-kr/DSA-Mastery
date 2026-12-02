#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> nearest(const vector<vector<int>>& grid) {
    int n = (int)grid.size(), m = (int)grid[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    vector<vector<int>> dist(n, vector<int>(m, 0));
    queue<pair<pair<int, int>, int>> q;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == 1) {
                q.push({{i, j}, 0});
                vis[i][j] = 1;
            }
        }
    }
    int delrow[4] = {-1, 0, 1, 0}, delcol[4] = {0, 1, 0, -1};
    while (!q.empty()) {
        auto [cell, steps] = q.front();
        q.pop();
        int r = cell.first, c = cell.second;
        dist[r][c] = steps;
        for (int k = 0; k < 4; k++) {
            int nr = r + delrow[k], nc = c + delcol[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc]) {
                vis[nr][nc] = 1;
                q.push({{nr, nc}, steps + 1});
            }
        }
    }
    return dist;
}

int main() {
    auto ans = nearest({{0,1,1,0},{1,1,0,0},{0,0,1,1}});
    for (const auto& row : ans) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\n";
    }
    return 0;
}
