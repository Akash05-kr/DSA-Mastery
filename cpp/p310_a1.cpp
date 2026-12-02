#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* findMin(TreeNode* root) {
    while (root->left != nullptr) root = root->left;
    return root;
}

TreeNode* deleteNode(TreeNode* root, int key) {
    if (!root) return nullptr;
    if (key < root->val) {
        root->left = deleteNode(root->left, key);
    } else if (key > root->val) {
        root->right = deleteNode(root->right, key);
    } else {
        if (!root->left) {
            TreeNode* temp = root->right;
            delete root;
            return temp;
        }
        if (!root->right) {
            TreeNode* temp = root->left;
            delete root;
            return temp;
        }
        TreeNode* succ = findMin(root->right);
        root->val = succ->val;
        root->right = deleteNode(root->right, succ->val);
    }
    return root;
}

void printInOrder(const TreeNode* r) { if (!r) return; printInOrder(r->left); cout << r->val << " "; printInOrder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = new TreeNode(5);
    root->left = new TreeNode(3); root->right = new TreeNode(6);
    root->left->left = new TreeNode(2); root->left->right = new TreeNode(4);
    root->right->right = new TreeNode(7);
    root = deleteNode(root, 3);
    printInOrder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
