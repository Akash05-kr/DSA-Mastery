#include <bits/stdc++.h>
using namespace std;

void dfs(int node, const vector<vector<int>>& adj, vector<int>& vis) {
    vis[node] = 1;
    for (int nbr : adj[node]) {
        if (!vis[nbr]) dfs(nbr, adj, vis);
    }
}

int countComponents(int n, const vector<pair<int, int>>& edges) {
    vector<vector<int>> adj(n + 1);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> vis(n + 1, 0);
    int components = 0;
    for (int i = 1; i <= n; i++) {
        if (!vis[i]) {
            components++;
            dfs(i, adj, vis);
        }
    }
    return components;
}

int main() {
    // PDF example: 10 nodes (1..10), 8 edges -> 4 components: {1,2,3,4}, {5,6,7}, {8,9}, {10}
    int n = 10;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{4,3},{5,6},{5,7},{6,7},{8,9}};
    cout << countComponents(n, edges) << "\n";
    return 0;
}
