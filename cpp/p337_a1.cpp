#include <bits/stdc++.h>
using namespace std;

bool dfs(int node, int col, vector<int>& color, const vector<vector<int>>& adj) {
    color[node] = col;
    for (int it : adj[node]) {
        if (color[it] == -1) {
            if (!dfs(it, 1 - col, color, adj)) return false;
        } else if (color[it] == col) {
            return false;
        }
    }
    return true;
}

bool isBipartite(int V, const vector<vector<int>>& adj) {
    vector<int> color(V, -1);
    for (int i = 0; i < V; i++) {
        if (color[i] == -1 && !dfs(i, 0, color, adj)) return false;
    }
    return true;
}

int main() {
    vector<vector<int>> nonBip = {{2, 3}, {3}, {0, 3}, {0, 2, 1}}; // odd cycle 0-2-3-0
    vector<vector<int>> bip = {{1, 2}, {0, 3}, {0, 3}, {1, 2}};   // 4-cycle 0-1-3-2-0
    cout << boolalpha << isBipartite(4, nonBip) << " " << isBipartite(4, bip) << "\n";
    return 0;
}
