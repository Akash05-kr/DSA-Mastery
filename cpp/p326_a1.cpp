#include <bits/stdc++.h>
using namespace std;

int countComponents(int V, const vector<vector<int>>& edges) {
    vector<vector<int>> adj(V);
    for (const auto& e : edges) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    vector<int> visited(V, 0);
    int components = 0;
    for (int i = 0; i < V; i++) {
        if (!visited[i]) {
            components++;
            queue<int> q;
            q.push(i);
            visited[i] = 1;
            while (!q.empty()) {
                int node = q.front();
                q.pop();
                for (int nbr : adj[node]) {
                    if (!visited[nbr]) {
                        visited[nbr] = 1;
                        q.push(nbr);
                    }
                }
            }
        }
    }
    return components;
}

int main() {
    cout << countComponents(5, {{0,1},{1,2},{3,4}}) << "\n";
    cout << countComponents(7, {{0,1},{1,2},{2,3},{4,5}}) << "\n";
    return 0;
}
