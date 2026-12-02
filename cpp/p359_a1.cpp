#include <bits/stdc++.h>
using namespace std;

int primMST(int V, const vector<vector<pair<int, int>>>& adj) {
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    vector<int> vis(V, 0);
    pq.push({0, 0}); // {edgeWeight, node}
    int sum = 0;
    while (!pq.empty()) {
        auto [wt, node] = pq.top();
        pq.pop();
        if (vis[node]) continue; // Already part of MST
        vis[node] = 1;
        sum += wt;
        for (auto [adjNode, edW] : adj[node]) {
            if (!vis[adjNode]) pq.push({edW, adjNode});
        }
    }
    return sum;
}

int main() {
    int V = 5;
    vector<vector<int>> edges = {{0,1,2},{0,2,1},{1,2,1},{2,3,2},{3,4,1},{4,2,2}};
    vector<vector<pair<int, int>>> adj(V);
    for (const auto& e : edges) {
        adj[e[0]].push_back({e[1], e[2]});
        adj[e[1]].push_back({e[0], e[2]});
    }
    cout << primMST(V, adj) << "\n";
    return 0;
}
