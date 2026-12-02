#include <bits/stdc++.h>
using namespace std;

bool isCyclicBFS(int V, const vector<vector<int>>& adj) {
    vector<int> indegree(V, 0);
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) indegree[it]++;
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    int count = 0;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        count++;
        for (int it : adj[node]) {
            if (--indegree[it] == 0) q.push(it);
        }
    }
    return count != V;
}

int main() {
    vector<vector<int>> cyc = {{1}, {2, 5}, {3}, {4}, {1}, {}};
    vector<vector<int>> dag = {{1, 2}, {2}, {}, {0, 2}};
    cout << boolalpha << isCyclicBFS(6, cyc) << " " << isCyclicBFS(4, dag) << "\n";
    return 0;
}
