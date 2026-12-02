#include <bits/stdc++.h>
using namespace std;

int swimInWater(const vector<vector<int>>& grid) {
    int n = (int)grid.size();
    using State = tuple<int, int, int>; // {maxElevationSoFar, r, c}
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<vector<int>> vis(n, vector<int>(n, 0));
    pq.push({grid[0][0], 0, 0});
    vis[0][0] = 1;
    int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
    while (!pq.empty()) {
        auto [time, r, c] = pq.top();
        pq.pop();
        if (r == n - 1 && c == n - 1) return time;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nc >= 0 && nr < n && nc < n && !vis[nr][nc]) {
                vis[nr][nc] = 1;
                pq.push({max(time, grid[nr][nc]), nr, nc});
            }
        }
    }
    return -1;
}

int main() {
    cout << swimInWater({{0,2},{1,3}}) << "\n";
    cout << swimInWater({{0,1,2,3,4},{24,23,22,21,5},{12,13,14,15,16},{11,17,18,19,20},{10,9,8,7,6}}) << "\n";
    return 0;
}
