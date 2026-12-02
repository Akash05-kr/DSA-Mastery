#include <bits/stdc++.h>
using namespace std;

vector<int> dijkstraSet(int V, const vector<vector<pair<int, int>>>& adj, int S) {
    set<pair<int, int>> st; // {dist, node}
    const int INF = 1e9;
    vector<int> dist(V, INF);
    dist[S] = 0;
    st.insert({0, S});
    while (!st.empty()) {
        auto [currDist, node] = *st.begin();
        st.erase(st.begin());
        for (auto [adjNode, wt] : adj[node]) {
            if (currDist + wt < dist[adjNode]) {
                if (dist[adjNode] != INF) st.erase({dist[adjNode], adjNode});
                dist[adjNode] = currDist + wt;
                st.insert({dist[adjNode], adjNode});
            }
        }
    }
    return dist;
}

int main() {
    vector<vector<pair<int, int>>> adj = {
        {{1, 1}, {2, 6}},
        {{2, 3}, {0, 1}},
        {{1, 3}, {0, 6}}
    };
    auto ans = dijkstraSet(3, adj, 2);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\n";
    return 0;
}
