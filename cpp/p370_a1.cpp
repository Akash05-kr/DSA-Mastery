#include <bits/stdc++.h>
using namespace std;

void dfsFinish(int node, vector<int>& vis, const vector<vector<int>>& adj, stack<int>& st) {
    vis[node] = 1;
    for (int it : adj[node]) {
        if (!vis[it]) dfsFinish(it, vis, adj, st);
    }
    st.push(node);
}

void dfsTranspose(int node, vector<int>& vis, const vector<vector<int>>& adjT) {
    vis[node] = 1;
    for (int it : adjT[node]) {
        if (!vis[it]) dfsTranspose(it, vis, adjT);
    }
}

int kosarajuSCC(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0);
    stack<int> st;
    // Step 1: Order nodes by decreasing finish time (DAG condensation source order)
    for (int i = 0; i < V; i++) {
        if (!vis[i]) dfsFinish(i, vis, adj, st);
    }
    // Step 2: Transpose all directed edges u -> v to v -> u
    vector<vector<int>> adjT(V);
    for (int i = 0; i < V; i++) {
        vis[i] = 0;
        for (int it : adj[i]) adjT[it].push_back(i);
    }
    // Step 3: Peel SCCs cleanly from reversed graph
    int scc = 0;
    while (!st.empty()) {
        int node = st.top();
        st.pop();
        if (!vis[node]) {
            scc++;
            dfsTranspose(node, vis, adjT);
        }
    }
    return scc;
}

int main() {
    int V = 5;
    vector<vector<int>> edges = {{1,0},{0,2},{2,1},{0,3},{3,4}};
    vector<vector<int>> adj(V);
    for (const auto& e : edges) adj[e[0]].push_back(e[1]);
    cout << kosarajuSCC(V, adj) << "\n";
    return 0;
}
