#include <bits/stdc++.h>
using namespace std;

vector<int> bfsOfGraph(int V, const vector<vector<int>>& adj) {
    vector<int> bfs;
    vector<int> vis(V, 0);
    queue<int> q;
    vis[0] = 1;
    q.push(0);
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        bfs.push_back(node);
        for (int it : adj[node]) {
            if (!vis[it]) {
                vis[it] = 1; // Mark visited ON PUSH to prevent duplicates in queue!
                q.push(it);
            }
        }
    }
    return bfs;
}

int main() {
    int V = 5;
    vector<vector<int>> adj(V);
    auto addEdge = [&](int u, int v) { adj[u].push_back(v); adj[v].push_back(u); };
    addEdge(0, 1); addEdge(1, 2); addEdge(1, 3); addEdge(0, 4);
    auto ans = bfsOfGraph(V, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
