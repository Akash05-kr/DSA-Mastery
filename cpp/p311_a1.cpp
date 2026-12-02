#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void inorder(const TreeNode* root, vector<int>& vals) {
    if (!root) return;
    inorder(root->left, vals);
    vals.push_back(root->val);
    inorder(root->right, vals);
}

pair<int, int> kLargesSmallBrute(const TreeNode* root, int k) {
    vector<int> vals;
    inorder(root, vals);
    int n = (int)vals.size();
    if (k < 1 || k > n) return {-1, -1};
    return {vals[k - 1], vals[n - k]};
}

int main() {
    TreeNode n3(3), n1(1), n4(4), n2(2);
    n3.left = &n1; n3.right = &n4; n1.right = &n2;
    auto [sm, lg] = kLargesSmallBrute(&n3, 1);
    cout << "[" << sm << ", " << lg << "]\n";
    return 0;
}
