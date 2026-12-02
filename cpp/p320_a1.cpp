#include <bits/stdc++.h>
using namespace std;

int main() {
    // Undirected graph: V = 5 (1..5), E = 6 edges
    int V = 5;
    vector<vector<int>> adj(V + 1);
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    int totalDegree = 0;
    for (int u = 1; u <= V; u++) totalDegree += (int)adj[u].size();
    cout << "Vertices=" << V << " Edges=" << edges.size()
         << " TotalDegree=" << totalDegree << " (2*E=" << 2 * edges.size() << ")\n";
    return 0;
}
