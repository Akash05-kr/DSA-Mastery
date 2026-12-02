#include <bits/stdc++.h>
using namespace std;

void solveMaze(int r, int c, int n, const vector<vector<int>>& maze,
               vector<vector<int>>& vis, string& path, vector<string>& res) {
    if (r == n - 1 && c == n - 1) {
        res.push_back(path);
        return;
    }
    static const int dr[4] = {1, 0, 0, -1};
    static const int dc[4] = {0, -1, 1, 0};
    static const char dir[4] = {'D', 'L', 'R', 'U'};
    vis[r][c] = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr >= 0 && nr < n && nc >= 0 && nc < n && maze[nr][nc] == 1 && !vis[nr][nc]) {
            path.push_back(dir[d]);
            solveMaze(nr, nc, n, maze, vis, path, res);
            path.pop_back();
        }
    }
    vis[r][c] = 0;
}

vector<string> findPath(const vector<vector<int>>& maze) {
    int n = (int)maze.size();
    if (n == 0 || maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return {};
    vector<vector<int>> vis(n, vector<int>(n, 0));
    vector<string> res;
    string path;
    solveMaze(0, 0, n, maze, vis, path, res);
    return res;
}

int main() {
    vector<vector<int>> grid = {
        {1, 0, 0, 0},
        {1, 1, 0, 1},
        {1, 1, 0, 0},
        {0, 1, 1, 1}
    };
    for (const auto& p : findPath(grid)) cout << p << " ";
    cout << "\n";
    return 0;
}
