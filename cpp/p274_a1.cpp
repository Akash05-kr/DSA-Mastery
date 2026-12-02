#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<vector<int>> levelOrderLevels(Node* root) {
    vector<vector<int>> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        int sz = (int)q.size();
        vector<int> level;
        level.reserve(sz);
        for (int i = 0; i < sz; i++) {
            Node* curr = q.front();
            q.pop();
            level.push_back(curr->data);
            if (curr->left) q.push(curr->left);
            if (curr->right) q.push(curr->right);
        }
        res.push_back(move(level));
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    for (const auto& lvl : levelOrderLevels(&n1)) {
        for (size_t i = 0; i < lvl.size(); i++) cout << (i ? " " : "") << lvl[i];
        cout << "\n";
    }
    return 0;
}
