#include <bits/stdc++.h>
using namespace std;

void topoSort(int node, const vector<vector<pair<int, int>>>& adj, vector<int>& vis, stack<int>& st) {
    vis[node] = 1;
    for (auto [v, wt] : adj[node]) {
        if (!vis[v]) topoSort(v, adj, vis, st);
    }
    st.push(node);
}

vector<int> shortestPathDAG(int N, const vector<vector<int>>& edges, int src = 0) {
    vector<vector<pair<int, int>>> adj(N);
    for (const auto& e : edges) adj[e[0]].push_back({e[1], e[2]});
    vector<int> vis(N, 0);
    stack<int> st;
    for (int i = 0; i < N; i++) {
        if (!vis[i]) topoSort(i, adj, vis, st);
    }
    const int INF = 1e9;
    vector<int> dist(N, INF);
    dist[src] = 0;
    while (!st.empty()) {
        int node = st.top();
        st.pop();
        if (dist[node] != INF) {
            for (auto [v, wt] : adj[node]) {
                if (dist[node] + wt < dist[v]) dist[v] = dist[node] + wt;
            }
        }
    }
    for (int i = 0; i < N; i++) {
        if (dist[i] == INF) dist[i] = -1;
    }
    return dist;
}

int main() {
    auto a1 = shortestPathDAG(6, {{0,1,2},{0,4,1},{4,5,4},{4,2,2},{1,2,3},{2,3,6},{5,3,1}});
    for (size_t i = 0; i < a1.size(); i++) cout << (i ? " " : "") << a1[i];
    cout << "\n";
    auto a2 = shortestPathDAG(7, {{0,4,2},{0,5,3},{5,4,1},{4,6,3},{4,2,1},{6,1,2},{2,3,3},{1,3,1}});
    for (size_t i = 0; i < a2.size(); i++) cout << (i ? " " : "") << a2[i];
    cout << "\n";
    return 0;
}
