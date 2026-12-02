#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 5;
    vector<tuple<int, int, int>> edges = {{1,2,4},{1,3,2},{2,4,7},{3,4,1}};
    vector<vector<pair<int, int>>> adj(n + 1);
    for (auto [u, v, wt] : edges) {
        adj[u].push_back({v, wt});
        adj[v].push_back({u, wt});
    }
    cout << "adj[1]:";
    for (auto [nbr, wt] : adj[1]) cout << " (" << nbr << "," << wt << ")";
    cout << "\n";
    return 0;
}
