#include <bits/stdc++.h>
using namespace std;

vector<int> shortestPathUnitUndirected(int N, const vector<vector<int>>& edges, int src) {
    vector<vector<int>> adj(N);
    for (const auto& e : edges) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    const int INF = 1e9;
    vector<int> dist(N, INF);
    dist[src] = 0;
    queue<int> q;
    q.push(src);
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        for (int it : adj[node]) {
            if (dist[node] + 1 < dist[it]) {
                dist[it] = dist[node] + 1;
                q.push(it);
            }
        }
    }
    for (int i = 0; i < N; i++) {
        if (dist[i] == INF) dist[i] = -1;
    }
    return dist;
}

int main() {
    auto ans = shortestPathUnitUndirected(9, {{0,1},{0,3},{3,4},{4,5},{5,6},{1,2},{2,6},{6,7},{7,8},{6,8}}, 0);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
