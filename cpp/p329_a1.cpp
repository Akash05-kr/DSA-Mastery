#include <bits/stdc++.h>
using namespace std;

bool detect(int src, const vector<vector<int>>& adj, vector<int>& vis) {
    vis[src] = 1;
    queue<pair<int, int>> q;
    q.push({src, -1});
    while (!q.empty()) {
        auto [node, parent] = q.front();
        q.pop();
        for (int adjacentNode : adj[node]) {
            if (!vis[adjacentNode]) {
                vis[adjacentNode] = 1;
                q.push({adjacentNode, node});
            } else if (adjacentNode != parent) {
                return true;
            }
        }
    }
    return false;
}

bool isCycleBFS(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0);
    for (int i = 0; i < V; i++) {
        if (!vis[i] && detect(i, adj, vis)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> treeAdj = {{}, {2}, {1, 3}, {2}};
    vector<vector<int>> cycAdj = {{}, {2, 3}, {1, 3}, {1, 2}};
    cout << boolalpha << isCycleBFS(4, treeAdj) << " " << isCycleBFS(4, cycAdj) << "\n";
    return 0;
}
