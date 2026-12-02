#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 5;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    vector<vector<int>> adj(n + 1, vector<int>(n + 1, 0));
    for (auto [u, v] : edges) {
        adj[u][v] = 1;
        adj[v][u] = 1;
    }
    cout << "edge(1,2)=" << adj[1][2] << " edge(5,1)=" << adj[5][1] << "\n";
    return 0;
}
