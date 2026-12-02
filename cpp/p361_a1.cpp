#include <bits/stdc++.h>
using namespace std;

class DisjointSet {
    vector<int> parent, size;
public:
    DisjointSet(int n) {
        parent.resize(n + 1);
        size.resize(n + 1, 1);
        for (int i = 0; i <= n; i++) parent[i] = i;
    }
    int findUPar(int node) {
        if (node == parent[node]) return node;
        return parent[node] = findUPar(parent[node]);
    }
    void unionBySize(int u, int v) {
        int pu = findUPar(u), pv = findUPar(v);
        if (pu == pv) return;
        if (size[pu] < size[pv]) {
            parent[pu] = pv;
            size[pv] += size[pu];
        } else {
            parent[pv] = pu;
            size[pu] += size[pv];
        }
    }
    int compSize(int u) { return size[findUPar(u)]; }
};
int kruskalMST(int V, vector<tuple<int, int, int>>& edges) {
    sort(edges.begin(), edges.end()); // sort ascending by weight
    DisjointSet ds(V);
    int mstWeight = 0, edgesUsed = 0;
    for (auto [wt, u, v] : edges) {
        if (ds.findUPar(u) != ds.findUPar(v)) {
            mstWeight += wt;
            ds.unionBySize(u, v);
            if (++edgesUsed == V - 1) break;
        }
    }
    return mstWeight;
}

int main() {
    vector<tuple<int, int, int>> edges = {{1, 0, 1}, {2, 1, 2}, {3, 2, 3}, {4, 0, 3}};
    cout << kruskalMST(4, edges) << "\n";
    return 0;
}
