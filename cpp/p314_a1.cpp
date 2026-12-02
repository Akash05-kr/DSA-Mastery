#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* insertBST(TreeNode* root, int key) {
    if (!root) return new TreeNode(key);
    if (key < root->val) root->left = insertBST(root->left, key);
    else if (key > root->val) root->right = insertBST(root->right, key);
    return root;
}

TreeNode* bstFromPreorderInsert(const vector<int>& pre) {
    TreeNode* root = nullptr;
    for (int key : pre) root = insertBST(root, key);
    return root;
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = bstFromPreorderInsert({10, 5, 1, 7, 40, 50});
    inorder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
