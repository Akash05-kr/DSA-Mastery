#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
void dfsLeft(const Node* root, int level, vector<int>& res) {
    if (!root) return;
    if ((int)res.size() == level) res.push_back(root->data);
    dfsLeft(root->left, level + 1, res);
    dfsLeft(root->right, level + 1, res);
}

void dfsRight(const Node* root, int level, vector<int>& res) {
    if (!root) return;
    if ((int)res.size() == level) res.push_back(root->data);
    dfsRight(root->right, level + 1, res);
    dfsRight(root->left, level + 1, res);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.right = &n4; n4.left = &n5;
    vector<int> lv, rv;
    dfsLeft(&n1, 0, lv);
    dfsRight(&n1, 0, rv);
    for (size_t i = 0; i < lv.size(); i++) cout << (i ? " " : "") << lv[i];
    cout << "\n";
    for (size_t i = 0; i < rv.size(); i++) cout << (i ? " " : "") << rv[i];
    cout << "\n";
    return 0;
}
