#include <bits/stdc++.h>
using namespace std;

void dfs(int node, const vector<vector<int>>& adj, vector<int>& vis) {
    vis[node] = 1;
    for (int it = 0; it < (int)adj.size(); it++) {
        if (adj[node][it] == 1 && !vis[it]) dfs(it, adj, vis);
    }
}

int numProvinces(const vector<vector<int>>& adj) {
    int V = (int)adj.size();
    vector<int> vis(V, 0);
    int count = 0;
    for (int i = 0; i < V; i++) {
        if (!vis[i]) {
            count++;
            dfs(i, adj, vis);
        }
    }
    return count;
}

int main() {
    cout << numProvinces({{1,0,1},{0,1,0},{1,0,1}}) << "\n";
    cout << numProvinces({{1,0,0,1},{0,1,1,0},{0,1,1,0},{1,0,0,1}}) << "\n";
    return 0;
}
