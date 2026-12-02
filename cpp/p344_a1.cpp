#include <bits/stdc++.h>
using namespace std;

string findOrder(const vector<string>& dict, int K) {
    int N = (int)dict.size();
    vector<vector<int>> adj(K);
    for (int i = 0; i < N - 1; i++) {
        const string& s1 = dict[i];
        const string& s2 = dict[i + 1];
        int len = (int)min(s1.size(), s2.size());
        bool foundDiff = false;
        for (int j = 0; j < len; j++) {
            if (s1[j] != s2[j]) {
                adj[s1[j] - 'a'].push_back(s2[j] - 'a');
                foundDiff = true;
                break;
            }
        }
        // Prefix impossibility: longer string cannot precede its own strict prefix ("abc" before "ab")!
        if (!foundDiff && s1.size() > s2.size()) return "";
    }
    vector<int> indegree(K, 0);
    for (int u = 0; u < K; u++) {
        for (int v : adj[u]) indegree[v]++;
    }
    queue<int> q;
    for (int i = 0; i < K; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    string ans;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        ans += char(node + 'a');
        for (int nbr : adj[node]) {
            if (--indegree[nbr] == 0) q.push(nbr);
        }
    }
    return (int)ans.size() == K ? ans : "";
}

int main() {
    cout << findOrder({"baa","abcd","abca","cab","cad"}, 4) << "\n";
    cout << findOrder({"caa","aaa","aab"}, 3) << "\n";
    cout << (findOrder({"abc","ab"}, 3).empty() ? "INVALID" : "OK") << "\n";
    return 0;
}
