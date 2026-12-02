#include <bits/stdc++.h>
using namespace std;

vector<int> topoSortKahn(int V, const vector<vector<int>>& adj) {
    vector<int> inDegree(V, 0), ans;
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) inDegree[it]++;
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (inDegree[i] == 0) q.push(i);
    }
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        ans.push_back(node);
        for (int it : adj[node]) {
            if (--inDegree[it] == 0) q.push(it);
        }
    }
    return ans;
}

int main() {
    vector<vector<int>> adj = {{}, {}, {3}, {1}, {0, 1}, {0, 2}};
    auto ans = topoSortKahn(6, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
