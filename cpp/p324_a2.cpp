#include <bits/stdc++.h>
using namespace std;

void dfs(int v, const vector<vector<int>>& adj, vector<int>& visited, vector<int>& result) {
    visited[v] = 1;
    result.push_back(v);
    for (int u : adj[v]) {
        if (!visited[u]) dfs(u, adj, visited, result);
    }
}

vector<int> dfsOfGraph(int V, const vector<vector<int>>& adj) {
    vector<int> visited(V, 0), result;
    for (int i = 0; i < V; i++) {
        if (!visited[i]) dfs(i, adj, visited, result);
    }
    return result;
}

int main() {
    int V = 6;
    vector<vector<int>> adj = {{1, 2}, {0}, {0}, {4}, {3}, {}};
    auto ans = dfsOfGraph(V, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
