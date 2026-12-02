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
int makeConnected(int n, const vector<vector<int>>& connections) {
    if ((int)connections.size() < n - 1) return -1;
    DisjointSet ds(n);
    int components = n;
    for (const auto& edge : connections) {
        if (ds.findUPar(edge[0]) != ds.findUPar(edge[1])) {
            ds.unionBySize(edge[0], edge[1]);
            components--;
        }
    }
    return components - 1;
}

int main() {
    cout << makeConnected(6, {{0,1},{0,2},{0,3},{1,4}}) << "\n"; // 4 < 5 edges -> -1
    cout << makeConnected(6, {{0,1},{0,2},{0,3},{1,2},{1,3}}) << "\n"; // 3 comps, extra edges >= 2 -> 2
    return 0;
}
