#include <bits/stdc++.h>
using namespace std;

bool canFinish(int numCourses, const vector<vector<int>>& prerequisites) {
    vector<vector<int>> adj(numCourses);
    vector<int> inDegree(numCourses, 0);
    for (const auto& p : prerequisites) {
        int a = p[0], b = p[1];
        adj[b].push_back(a); // b must precede a
        inDegree[a]++;
    }
    queue<int> q;
    for (int i = 0; i < numCourses; i++) {
        if (inDegree[i] == 0) q.push(i);
    }
    int cnt = 0;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        cnt++;
        for (int nei : adj[node]) {
            if (--inDegree[nei] == 0) q.push(nei);
        }
    }
    return cnt == numCourses;
}

int main() {
    cout << boolalpha << canFinish(4, {{1,0},{2,1},{3,2}}) << "\n";
    cout << boolalpha << canFinish(2, {{1,0},{0,1}}) << "\n";
    return 0;
}
