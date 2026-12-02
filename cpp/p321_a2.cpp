#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 5;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    vector<vector<int>> adj(n + 1);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    cout << "adj[4]:";
    for (int x : adj[4]) cout << " " << x;
    cout << "\n";
    return 0;
}
