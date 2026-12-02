#include <bits/stdc++.h>
using namespace std;

vector<int> dijkstraPQ(int V, const vector<vector<pair<int, int>>>& adj, int src) {
    const int INF = 1e9;
    vector<int> dist(V, INF);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    dist[src] = 0;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [currDist, node] = pq.top();
        pq.pop();
        if (currDist > dist[node]) continue; // Skip outdated lazy duplicate
        for (auto [next, wt] : adj[node]) {
            if (dist[node] + wt < dist[next]) {
                dist[next] = dist[node] + wt;
                pq.push({dist[next], next});
            }
        }
    }
    return dist;
}

int main() {
    int V = 5;
    vector<vector<pair<int, int>>> adj(V);
    adj[0].push_back({1, 2}); adj[0].push_back({2, 4});
    adj[1].push_back({2, 1}); adj[1].push_back({3, 7});
    adj[2].push_back({4, 3}); adj[3].push_back({4, 2});
    auto dist = dijkstraPQ(V, adj, 0);
    for (size_t i = 0; i < dist.size(); i++) cout << (i ? " " : "") << dist[i];
    cout << "\n";
    return 0;
}
