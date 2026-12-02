#include <bits/stdc++.h>
using namespace std;

bool dfsCheck(int node, const vector<vector<int>>& adj, vector<int>& vis, vector<int>& pathVis) {
    vis[node] = 1;
    pathVis[node] = 1;
    for (int it : adj[node]) {
        if (!vis[it]) {
            if (dfsCheck(it, adj, vis, pathVis)) return true;
        } else if (pathVis[it]) {
            return true;
        }
    }
    pathVis[node] = 0; // Backtrack off active recursion path!
    return false;
}

bool isCyclicDFS(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0), pathVis(V, 0);
    for (int i = 0; i < V; i++) {
        if (!vis[i] && dfsCheck(i, adj, vis, pathVis)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> adjCyc = {{},{2},{3},{4,7},{5},{6},{},{5},{9},{10},{8}};
    vector<vector<int>> adjDag = {{},{2},{3},{4},{}};
    cout << boolalpha << isCyclicDFS(11, adjCyc) << " " << isCyclicDFS(5, adjDag) << "\n";
    return 0;
}
