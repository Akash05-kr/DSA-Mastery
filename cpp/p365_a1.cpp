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
vector<int> numOfIslandsOnline(int n, int m, const vector<vector<int>>& operators) {
    DisjointSet ds(n * m);
    vector<vector<int>> vis(n, vector<int>(m, 0));
    vector<int> ans;
    ans.reserve(operators.size());
    int cnt = 0;
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    for (const auto& op : operators) {
        int r = op[0], c = op[1];
        if (vis[r][c]) {
            ans.push_back(cnt);
            continue;
        }
        vis[r][c] = 1;
        cnt++;
        int node = r * m + c;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && vis[nr][nc]) {
                int adjNode = nr * m + nc;
                if (ds.findUPar(node) != ds.findUPar(adjNode)) {
                    cnt--;
                    ds.unionBySize(node, adjNode);
                }
            }
        }
        ans.push_back(cnt);
    }
    return ans;
}

int main() {
    auto r1 = numOfIslandsOnline(4, 5, {{1,1},{0,1},{3,3},{3,4}});
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\n";
    auto r2 = numOfIslandsOnline(4, 5, {{0,0},{0,0},{1,1},{1,0},{0,1},{0,3},{1,3},{0,4},{3,2},{2,2},{1,2},{0,2}});
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
