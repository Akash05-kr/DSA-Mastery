#include <bits/stdc++.h>
using namespace std;

vector<int> findOrder(int numCourses, const vector<vector<int>>& prerequisites) {
    vector<vector<int>> adj(numCourses);
    vector<int> inDegree(numCourses, 0);
    for (const auto& p : prerequisites) {
        int a = p[0], b = p[1];
        adj[b].push_back(a);
        inDegree[a]++;
    }
    queue<int> q;
    for (int i = 0; i < numCourses; i++) {
        if (inDegree[i] == 0) q.push(i);
    }
    vector<int> order;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        order.push_back(node);
        for (int nei : adj[node]) {
            if (--inDegree[nei] == 0) q.push(nei);
        }
    }
    if ((int)order.size() == numCourses) return order;
    return {};
}

int main() {
    auto ord1 = findOrder(4, {{1,0},{2,0},{3,1},{3,2}});
    for (size_t i = 0; i < ord1.size(); i++) cout << (i ? " " : "") << ord1[i];
    cout << "\n";
    auto ord2 = findOrder(2, {{1,0},{0,1}});
    cout << "cyc_size=" << ord2.size() << "\n";
    return 0;
}
