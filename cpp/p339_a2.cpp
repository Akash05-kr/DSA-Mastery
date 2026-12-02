#include <bits/stdc++.h>
using namespace std;

vector<int> topoSortKahn(int V, const vector<vector<int>>& adj) {
    vector<int> indegree(V, 0);
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) indegree[it]++;
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    vector<int> topo;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        topo.push_back(node);
        for (int it : adj[node]) {
            if (--indegree[it] == 0) q.push(it);
        }
    }
    return topo;
}

int main() {
    vector<vector<int>> adj = {{}, {}, {3}, {1}, {0, 1}, {0, 2}};
    auto res = topoSortKahn(6, adj);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
