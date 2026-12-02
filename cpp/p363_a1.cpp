#include <bits/stdc++.h>
using namespace std;

class MapDSU {
    unordered_map<int, int> parent;
public:
    int find(int x) {
        auto it = parent.find(x);
        if (it == parent.end()) return parent[x] = x;
        if (it->second == x) return x;
        return it->second = find(it->second);
    }
    void unite(int x, int y) {
        int px = find(x), py = find(y);
        if (px != py) parent[px] = py;
    }
};

int removeStones(const vector<vector<int>>& stones) {
    MapDSU dsu;
    const int OFFSET = 10001; // Distinct namespace for column indices (0 <= x,y <= 10^4)
    for (const auto& s : stones) dsu.unite(s[0], s[1] + OFFSET);
    unordered_set<int> components;
    for (const auto& s : stones) components.insert(dsu.find(s[0]));
    return (int)stones.size() - (int)components.size();
}

int main() {
    cout << removeStones({{0,0},{0,1},{1,0},{1,2},{2,1},{2,2}}) << "\n";
    return 0;
}
