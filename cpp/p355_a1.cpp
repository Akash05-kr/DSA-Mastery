#include <bits/stdc++.h>
using namespace std;

vector<int> bellmanFord(int V, const vector<vector<int>>& edges, int S) {
    const int INF = 1e8;
    vector<int> dist(V, INF);
    dist[S] = 0;
    for (int i = 0; i < V - 1; i++) {
        for (const auto& it : edges) {
            int u = it[0], v = it[1], wt = it[2];
            if (dist[u] != INF && dist[u] + wt < dist[v]) {
                dist[v] = dist[u] + wt;
            }
        }
    }
    // V-th pass: any further relaxation proves a negative-weight cycle!
    for (const auto& it : edges) {
        int u = it[0], v = it[1], wt = it[2];
        if (dist[u] != INF && dist[u] + wt < dist[v]) {
            return {-1};
        }
    }
    return dist;
}

int main() {
    vector<vector<int>> edges = {
        {3,2,6},{5,3,1},{0,1,5},{1,5,-3},{1,2,-2},{3,4,-2},{2,4,3}
    };
    auto ans = bellmanFord(6, edges, 0);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
