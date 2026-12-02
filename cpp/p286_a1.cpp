#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<int> topView(Node* root) {
    vector<int> ans;
    if (!root) return ans;
    map<int, int> mpp; // vertical -> first value seen in BFS
    queue<pair<Node*, int>> q;
    q.push({root, 0});
    while (!q.empty()) {
        auto [node, vertical] = q.front();
        q.pop();
        if (mpp.find(vertical) == mpp.end()) {
            mpp[vertical] = node->data;
        }
        if (node->left) q.push({node->left, vertical - 1});
        if (node->right) q.push({node->right, vertical + 1});
    }
    for (const auto& [v, val] : mpp) ans.push_back(val);
    return ans;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n10(10), n9(9), n11(11);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n10;
    n3.left = &n9; n3.right = &n11;
    auto res = topView(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
