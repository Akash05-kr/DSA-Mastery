#include <bits/stdc++.h>
using namespace std;

int shortestPathMaze(const vector<vector<int>>& grid, pair<int, int> source, pair<int, int> destination) {
    if (grid.empty() || grid[0].empty()) return -1;
    int n = (int)grid.size(), m = (int)grid[0].size();
    if (grid[source.first][source.second] == 0 || grid[destination.first][destination.second] == 0) return -1;
    if (source == destination) return 0;
    vector<vector<int>> dist(n, vector<int>(m, 1e9));
    queue<pair<int, pair<int, int>>> q;
    dist[source.first][source.second] = 0;
    q.push({0, source});
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    while (!q.empty()) {
        auto [dis, cell] = q.front();
        q.pop();
        auto [r, c] = cell;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && grid[nr][nc] == 1 && dis + 1 < dist[nr][nc]) {
                dist[nr][nc] = dis + 1;
                if (nr == destination.first && nc == destination.second) return dis + 1;
                q.push({dis + 1, {nr, nc}});
            }
        }
    }
    return -1;
}

int main() {
    vector<vector<int>> grid = {
        {1,1,1,1},
        {1,1,0,1},
        {1,1,1,1},
        {1,1,0,0},
        {1,0,0,1}
    };
    cout << shortestPathMaze(grid, {0, 1}, {2, 2}) << "\n";
    cout << shortestPathMaze(grid, {0, 1}, {4, 3}) << "\n";
    return 0;
}
