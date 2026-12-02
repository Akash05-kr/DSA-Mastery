#include <bits/stdc++.h>
using namespace std;

void dfs(int node, int parent, int& timer, const vector<vector<int>>& adj,
         vector<int>& vis, vector<int>& tin, vector<int>& low, vector<vector<int>>& bridges) {
    vis[node] = 1;
    tin[node] = low[node] = timer++;
    for (int it : adj[node]) {
        if (it == parent) continue;
        if (!vis[it]) {
            dfs(it, node, timer, adj, vis, tin, low, bridges);
            low[node] = min(low[node], low[it]);
            if (low[it] > tin[node]) {
                bridges.push_back({node, it});
            }
        } else {
            low[node] = min(low[node], tin[it]);
        }
    }
}

vector<vector<int>> criticalConnections(int n, const vector<vector<int>>& connections) {
    vector<vector<int>> adj(n);
    for (const auto& e : connections) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    vector<int> vis(n, 0), tin(n, 0), low(n, 0);
    vector<vector<int>> bridges;
    int timer = 1;
    for (int i = 0; i < n; i++) {
        if (!vis[i]) dfs(i, -1, timer, adj, vis, tin, low, bridges);
    }
    return bridges;
}

int main() {
    auto ans = criticalConnections(4, {{0,1},{1,2},{2,0},{1,3}});
    for (size_t i = 0; i < ans.size(); i++) {
        cout << (i ? " " : "") << "[" << ans[i][0] << "," << ans[i][1] << "]";
    }
    cout << "\n";
    return 0;
}
