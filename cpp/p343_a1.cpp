#include <bits/stdc++.h>
using namespace std;

vector<int> eventualSafeNodes(int V, const vector<vector<int>>& adj) {
    vector<vector<int>> adjRev(V);
    vector<int> indegree(V, 0);
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) {
            adjRev[it].push_back(i);
            indegree[i]++; // outdegree in original == indegree in reversed!
        }
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    vector<int> safeNodes;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        safeNodes.push_back(node);
        for (int it : adjRev[node]) {
            if (--indegree[it] == 0) q.push(it);
        }
    }
    sort(safeNodes.begin(), safeNodes.end());
    return safeNodes;
}

int main() {
    vector<vector<int>> adj = {
        {1}, {2}, {3, 4}, {4, 5}, {6}, {6}, {7}, {}, {1, 9}, {10}, {8}, {9}
    };
    auto ans = eventualSafeNodes(12, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
