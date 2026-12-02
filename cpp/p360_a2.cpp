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
int main() {
    DisjointSet ds(7);
    ds.unionBySize(1, 2); ds.unionBySize(2, 3);
    ds.unionBySize(4, 5); ds.unionBySize(6, 7); ds.unionBySize(5, 6);
    cout << (ds.findUPar(3) == ds.findUPar(7) ? "Same" : "Not same") << "\n";
    ds.unionBySize(3, 7);
    cout << (ds.findUPar(3) == ds.findUPar(7) ? "Same" : "Not same") << " size=" << ds.compSize(3) << "\n";
    return 0;
}
