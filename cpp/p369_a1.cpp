#include <bits/stdc++.h>
using namespace std;

void dfs(int node, int parent, int& timer, const vector<vector<int>>& adj,
         vector<int>& vis, vector<int>& tin, vector<int>& low, vector<int>& mark) {
    vis[node] = 1;
    tin[node] = low[node] = timer++;
    int child = 0;
    for (int it : adj[node]) {
        if (it == parent) continue;
        if (!vis[it]) {
            dfs(it, node, timer, adj, vis, tin, low, mark);
            low[node] = min(low[node], low[it]);
            if (low[it] >= tin[node] && parent != -1) {
                mark[node] = 1;
            }
            child++;
        } else {
            // MUST use tin[it] (NOT low[it]!) for Articulation Points!
            low[node] = min(low[node], tin[it]);
        }
    }
    if (parent == -1 && child > 1) mark[node] = 1;
}

vector<int> articulationPoints(int n, const vector<vector<int>>& adj) {
    vector<int> vis(n, 0), tin(n, 0), low(n, 0), mark(n, 0);
    int timer = 1;
    for (int i = 0; i < n; i++) {
        if (!vis[i]) dfs(i, -1, timer, adj, vis, tin, low, mark);
    }
    vector<int> ans;
    for (int i = 0; i < n; i++) {
        if (mark[i]) ans.push_back(i);
    }
    return ans.empty() ? vector<int>{-1} : ans;
}

int main() {
    int n = 5;
    vector<vector<int>> edges = {{0,1},{1,4},{2,4},{2,3},{3,4}};
    vector<vector<int>> adj(n);
    for (const auto& e : edges) { adj[e[0]].push_back(e[1]); adj[e[1]].push_back(e[0]); }
    auto res = articulationPoints(n, adj);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
