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
int largestIsland(const vector<vector<int>>& grid) {
    int n = (int)grid.size();
    DisjointSet ds(n * n);
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] == 0) continue;
            for (int d = 0; d < 4; d++) {
                int ni = i + dr[d], nj = j + dc[d];
                if (ni >= 0 && ni < n && nj >= 0 && nj < n && grid[ni][nj] == 1) {
                    ds.unionBySize(i * n + j, ni * n + nj);
                }
            }
        }
    }
    int ans = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] == 1) continue;
            unordered_set<int> comps;
            for (int d = 0; d < 4; d++) {
                int ni = i + dr[d], nj = j + dc[d];
                if (ni >= 0 && ni < n && nj >= 0 && nj < n && grid[ni][nj] == 1) {
                    comps.insert(ds.findUPar(ni * n + nj));
                }
            }
            int totalSize = 1;
            for (int root : comps) totalSize += ds.compSize(root);
            ans = max(ans, totalSize);
        }
    }
    // Edge case: matrix has NO '0' cells (all 1s)
    for (int i = 0; i < n * n; i++) ans = max(ans, ds.compSize(i));
    return ans;
}

int main() {
    cout << largestIsland({{1,0},{0,1}}) << "\n";
    cout << largestIsland({{1,1},{1,1}}) << "\n";
    return 0;
}
