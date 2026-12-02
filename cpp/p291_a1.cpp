#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int data;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int val) : data(val) {}
};

TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    if (!root || root == p || root == q) return root;
    TreeNode* left = lowestCommonAncestor(root->left, p, q);
    TreeNode* right = lowestCommonAncestor(root->right, p, q);
    if (left && right) return root;
    return left ? left : right;
}

int main() {
    TreeNode n3(3), n5(5), n1(1), n6(6), n2(2), n0(0), n8(8);
    n3.left = &n5; n3.right = &n1; n5.left = &n6; n5.right = &n2; n1.left = &n0; n1.right = &n8;
    cout << lowestCommonAncestor(&n3, &n5, &n1)->data << "\n";
    cout << lowestCommonAncestor(&n3, &n5, &n6)->data << "\n";
    return 0;
}
