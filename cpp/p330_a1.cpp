#include <bits/stdc++.h>
using namespace std;

bool dfs(int node, int parent, const vector<vector<int>>& adj, vector<int>& visited) {
    visited[node] = 1;
    for (int neighbor : adj[node]) {
        if (!visited[neighbor]) {
            if (dfs(neighbor, node, adj, visited)) return true;
        } else if (neighbor != parent) {
            return true;
        }
    }
    return false;
}

bool isCycleDFS(int V, const vector<vector<int>>& adj) {
    vector<int> visited(V, 0);
    for (int i = 0; i < V; i++) {
        if (!visited[i] && dfs(i, -1, adj, visited)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> adj(5);
    auto add = [&](int u, int v) { adj[u].push_back(v); adj[v].push_back(u); };
    add(0, 1); add(1, 2); add(2, 3); add(3, 4); add(4, 1);
    cout << boolalpha << isCycleDFS(5, adj) << "\n";
    return 0;
}
