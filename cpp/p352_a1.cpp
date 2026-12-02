#include <bits/stdc++.h>
using namespace std;

int networkDelayTime(const vector<vector<int>>& times, int n, int k) {
    vector<vector<pair<int, int>>> adj(n + 1);
    for (const auto& t : times) adj[t[0]].push_back({t[1], t[2]});
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    vector<int> dist(n + 1, INT_MAX);
    dist[k] = 0;
    pq.push({0, k});
    while (!pq.empty()) {
        auto [time, node] = pq.top();
        pq.pop();
        if (time > dist[node]) continue;
        for (auto [v, wt] : adj[node]) {
            if (time + wt < dist[v]) {
                dist[v] = time + wt;
                pq.push({dist[v], v});
            }
        }
    }
    int ans = *max_element(dist.begin() + 1, dist.end());
    return ans == INT_MAX ? -1 : ans;
}

int main() {
    cout << networkDelayTime({{2,1,1},{2,3,1},{3,4,1}}, 4, 2) << "\n";
    return 0;
}
