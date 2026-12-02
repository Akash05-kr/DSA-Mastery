#include <bits/stdc++.h>
using namespace std;

bool isSafeColor(int node, const vector<int>& color, const vector<vector<int>>& adj, int c) {
    for (int nei : adj[node]) {
        if (color[nei] == c) return false;
    }
    return true;
}

bool solveColoring(int node, int m, int n, vector<int>& color, const vector<vector<int>>& adj) {
    if (node == n) return true;
    for (int c = 1; c <= m; c++) {
        if (isSafeColor(node, color, adj, c)) {
            color[node] = c;
            if (solveColoring(node + 1, m, n, color, adj)) return true;
            color[node] = 0;
        }
    }
    return false;
}

bool graphColoring(int n, int m, const vector<pair<int, int>>& edges) {
    vector<vector<int>> adj(n);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> color(n, 0);
    return solveColoring(0, m, n, color, adj);
}

int main() {
    cout << graphColoring(4, 3, {{0,1},{1,2},{2,3},{3,0},{0,2}}) << "\n";
    cout << graphColoring(3, 2, {{0,1},{1,2},{0,2}}) << "\n";
    return 0;
}
