#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* insertIntoBST(TreeNode* root, int key) {
    if (!root) return new TreeNode(key);
    TreeNode* curr = root;
    while (true) {
        if (key < curr->val) {
            if (curr->left) curr = curr->left;
            else { curr->left = new TreeNode(key); break; }
        } else if (key > curr->val) {
            if (curr->right) curr = curr->right;
            else { curr->right = new TreeNode(key); break; }
        } else {
            break; // Duplicate guard
        }
    }
    return root;
}

void printInOrder(const TreeNode* r) { if (!r) return; printInOrder(r->left); cout << r->val << " "; printInOrder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = nullptr;
    for (int x : {4, 2, 6, 1, 3, 5, 7, 8}) root = insertIntoBST(root, x);
    printInOrder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
