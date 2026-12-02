#include <bits/stdc++.h>
using namespace std;

int findCheapestPrice(int n, const vector<vector<int>>& flights, int src, int dst, int K) {
    vector<vector<pair<int, int>>> adj(n);
    for (const auto& f : flights) adj[f[0]].push_back({f[1], f[2]});
    queue<tuple<int, int, int>> q; // {stops, node, cost}
    q.push({0, src, 0});
    const int INF = 1e9;
    vector<int> dist(n, INF);
    dist[src] = 0;
    while (!q.empty()) {
        auto [stops, node, cost] = q.front();
        q.pop();
        if (stops > K) continue;
        for (auto [adjNode, edW] : adj[node]) {
            if (cost + edW < dist[adjNode]) {
                dist[adjNode] = cost + edW;
                q.push({stops + 1, adjNode, dist[adjNode]});
            }
        }
    }
    return dist[dst] == INF ? -1 : dist[dst];
}

int main() {
    cout << findCheapestPrice(4, {{0,1,100},{1,2,100},{2,0,100},{1,3,600},{2,3,200}}, 0, 3, 1) << "\n";
    return 0;
}
