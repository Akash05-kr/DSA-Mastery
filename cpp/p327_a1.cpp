#include <bits/stdc++.h>
using namespace std;

int orangesRotting(vector<vector<int>> grid) {
    if (grid.empty() || grid[0].empty()) return 0;
    int m = (int)grid.size(), n = (int)grid[0].size();
    int fresh = 0, minutes = 0;
    queue<pair<int, int>> q;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] == 2) q.push({i, j});
            else if (grid[i][j] == 1) fresh++;
        }
    }
    int dx[4] = {-1, 0, 1, 0}, dy[4] = {0, 1, 0, -1};
    while (!q.empty() && fresh > 0) {
        int k = (int)q.size();
        while (k--) {
            auto [x, y] = q.front();
            q.pop();
            for (int d = 0; d < 4; d++) {
                int nx = x + dx[d], ny = y + dy[d];
                if (nx >= 0 && ny >= 0 && nx < m && ny < n && grid[nx][ny] == 1) {
                    grid[nx][ny] = 2;
                    fresh--;
                    q.push({nx, ny});
                }
            }
        }
        minutes++;
    }
    return fresh == 0 ? minutes : -1;
}

int main() {
    cout << orangesRotting({{2,1,1},{1,1,0},{0,1,1}}) << "\n";
    cout << orangesRotting({{2,1,1},{0,1,1},{1,0,1}}) << "\n";
    return 0;
}
