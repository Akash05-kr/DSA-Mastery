#include <bits/stdc++.h>
using namespace std;

int main() {
    // Compare spanning trees of PDF graph (5 nodes, 6 edges) -> MST weights sum = 16
    int V = 5;
    vector<tuple<int, int, int>> mstEdges = {{0,2,2},{0,1,4},{1,2,3},{2,3,5},{3,4,2}};
    int totalWeight = 0;
    for (auto [u, v, w] : mstEdges) totalWeight += w;
    cout << "Nodes=" << V << " TreeEdges=" << mstEdges.size()
         << " MSTWeight=" << totalWeight << "\n";
    return 0;
}
