#include <bits/stdc++.h>
using namespace std;

int countPaths(int n, const vector<vector<int>>& roads) {
    vector<vector<pair<int, int>>> adj(n);
    for (const auto& it : roads) {
        adj[it[0]].push_back({it[1], it[2]});
        adj[it[1]].push_back({it[0], it[2]});
    }
    using State = pair<long long, int>;
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<long long> dist(n, LLONG_MAX);
    vector<int> ways(n, 0);
    dist[0] = 0;
    ways[0] = 1;
    pq.push({0, 0});
    const int MOD = 1e9 + 7;
    while (!pq.empty()) {
        auto [dis, node] = pq.top();
        pq.pop();
        if (dis > dist[node]) continue;
        for (auto [adjNode, edW] : adj[node]) {
            long long nd = dis + edW;
            if (nd < dist[adjNode]) {
                dist[adjNode] = nd;
                ways[adjNode] = ways[node];
                pq.push({nd, adjNode});
            } else if (nd == dist[adjNode]) {
                ways[adjNode] = (ways[adjNode] + ways[node]) % MOD;
            }
        }
    }
    return ways[n - 1] % MOD;
}

int main() {
    vector<vector<int>> roads = {
        {0,6,7},{0,1,2},{1,2,3},{1,3,3},{6,3,3},
        {3,5,1},{6,5,1},{2,5,1},{0,4,5},{4,6,2}
    };
    cout << countPaths(7, roads) << "\n";
    return 0;
}
