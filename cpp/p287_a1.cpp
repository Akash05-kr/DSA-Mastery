#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<int> bottomView(Node* root) {
    vector<int> ans;
    if (!root) return ans;
    map<int, int> mpp; // vertical -> latest (bottom-most) value in BFS
    queue<pair<Node*, int>> q;
    q.push({root, 0});
    while (!q.empty()) {
        auto [node, vertical] = q.front();
        q.pop();
        mpp[vertical] = node->data; // overwrite to keep deepest/rightmost
        if (node->left) q.push({node->left, vertical - 1});
        if (node->right) q.push({node->right, vertical + 1});
    }
    for (const auto& [v, val] : mpp) ans.push_back(val);
    return ans;
}

int main() {
    Node n1(1), n2(2), n4(4), n10(10), n5(5), n6(6), n3(3), n9(9), n11(11);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n10;
    n4.right = &n5; n5.right = &n6;
    n3.left = &n9; n3.right = &n11;
    auto res = bottomView(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
