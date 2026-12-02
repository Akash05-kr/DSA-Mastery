#include <bits/stdc++.h>
using namespace std;

vector<int> bfsDisconnected(int V, const vector<vector<int>>& adj) {
    vector<int> bfs;
    vector<int> vis(V, 0);
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (!vis[i]) {
            vis[i] = 1;
            q.push(i);
            while (!q.empty()) {
                int node = q.front();
                q.pop();
                bfs.push_back(node);
                for (int it : adj[node]) {
                    if (!vis[it]) {
                        vis[it] = 1;
                        q.push(it);
                    }
                }
            }
        }
    }
    return bfs;
}

int main() {
    int V = 6;
    vector<vector<int>> adj(V);
    auto addEdge = [&](int u, int v) { adj[u].push_back(v); adj[v].push_back(u); };
    addEdge(0, 1); addEdge(1, 2); addEdge(4, 5);
    auto ans = bfsDisconnected(V, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
