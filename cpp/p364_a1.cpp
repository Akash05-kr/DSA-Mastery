#include <bits/stdc++.h>
using namespace std;

class DisjointSet {
    vector<int> parent, size;
public:
    DisjointSet(int n) {
        parent.resize(n + 1);
        size.resize(n + 1, 1);
        for (int i = 0; i <= n; i++) parent[i] = i;
    }
    int findUPar(int node) {
        if (node == parent[node]) return node;
        return parent[node] = findUPar(parent[node]);
    }
    void unionBySize(int u, int v) {
        int pu = findUPar(u), pv = findUPar(v);
        if (pu == pv) return;
        if (size[pu] < size[pv]) {
            parent[pu] = pv;
            size[pv] += size[pu];
        } else {
            parent[pv] = pu;
            size[pu] += size[pv];
        }
    }
    int compSize(int u) { return size[findUPar(u)]; }
};
vector<vector<string>> accountsMerge(const vector<vector<string>>& details) {
    int n = (int)details.size();
    DisjointSet ds(n);
    unordered_map<string, int> mailToNode;
    for (int i = 0; i < n; i++) {
        for (int j = 1; j < (int)details[i].size(); j++) {
            const string& mail = details[i][j];
            auto it = mailToNode.find(mail);
            if (it == mailToNode.end()) mailToNode[mail] = i;
            else ds.unionBySize(i, it->second);
        }
    }
    vector<vector<string>> mergedMail(n);
    for (const auto& [mail, ownerIdx] : mailToNode) {
        mergedMail[ds.findUPar(ownerIdx)].push_back(mail);
    }
    vector<vector<string>> ans;
    for (int i = 0; i < n; i++) {
        if (mergedMail[i].empty()) continue;
        sort(mergedMail[i].begin(), mergedMail[i].end());
        vector<string> acc;
        acc.reserve(mergedMail[i].size() + 1);
        acc.push_back(details[i][0]);
        for (const string& m : mergedMail[i]) acc.push_back(m);
        ans.push_back(move(acc));
    }
    return ans;
}

int main() {
    vector<vector<string>> accounts = {
        {"John","j1@com","j2@com","j3@com"},
        {"John","j4@com"},
        {"Raj","r1@com","r2@com"},
        {"John","j1@com","j5@com"},
        {"Raj","r2@com","r3@com"},
        {"Mary","m1@com"}
    };
    auto res = accountsMerge(accounts);
    sort(res.begin(), res.end());
    for (const auto& acc : res) {
        for (size_t i = 0; i < acc.size(); i++) cout << (i ? " " : "") << acc[i];
        cout << "\n";
    }
    return 0;
}
