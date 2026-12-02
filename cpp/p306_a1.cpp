#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
const TreeNode* findMin(const TreeNode* root) {
    if (!root) return nullptr;
    while (root->left != nullptr) root = root->left;
    return root;
}

const TreeNode* findMax(const TreeNode* root) {
    if (!root) return nullptr;
    while (root->right != nullptr) root = root->right;
    return root;
}

int main() {
    TreeNode n8(8), n3(3), n10(10), n1(1), n6(6), n14(14);
    n8.left = &n3; n8.right = &n10;
    n3.left = &n1; n3.right = &n6;
    n10.right = &n14;
    cout << findMin(&n8)->val << " " << findMax(&n8)->val << "\n";
    return 0;
}
