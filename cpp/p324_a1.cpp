#include <bits/stdc++.h>
using namespace std;

void dfs(int v, const vector<vector<int>>& adj, vector<int>& visited, vector<int>& result) {
    visited[v] = 1;
    result.push_back(v);
    for (int u : adj[v]) {
        if (!visited[u]) dfs(u, adj, visited, result);
    }
}

int main() {
    int V = 5;
    vector<vector<int>> adj = {{1, 2}, {0, 3}, {0, 4}, {1}, {2}};
    vector<int> visited(V, 0), result;
    dfs(0, adj, visited, result);
    for (size_t i = 0; i < result.size(); i++) cout << (i ? " " : "") << result[i];
    cout << "\n";
    return 0;
}
