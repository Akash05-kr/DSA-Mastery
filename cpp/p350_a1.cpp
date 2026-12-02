#include <bits/stdc++.h>
using namespace std;

int minimumEffortPath(const vector<vector<int>>& heights) {
    int n = (int)heights.size(), m = (int)heights[0].size();
    using State = pair<int, pair<int, int>>; // {maxDiffSoFar, {r, c}}
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<vector<int>> dist(n, vector<int>(m, 1e9));
    dist[0][0] = 0;
    pq.push({0, {0, 0}});
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    while (!pq.empty()) {
        auto [diff, cell] = pq.top();
        pq.pop();
        auto [r, c] = cell;
        if (diff > dist[r][c]) continue;
        if (r == n - 1 && c == m - 1) return diff;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m) {
                int newEffort = max(diff, abs(heights[r][c] - heights[nr][nc]));
                if (newEffort < dist[nr][nc]) {
                    dist[nr][nc] = newEffort;
                    pq.push({newEffort, {nr, nc}});
                }
            }
        }
    }
    return 0;
}

int main() {
    cout << minimumEffortPath({{1,2,2},{3,8,2},{5,3,5}}) << "\n";
    return 0;
}
