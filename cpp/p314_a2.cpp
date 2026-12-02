#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* constructSplit(const vector<int>& pre, int low, int high) {
    if (low > high) return nullptr;
    TreeNode* root = new TreeNode(pre[low]);
    int i = low + 1;
    while (i <= high && pre[i] < root->val) i++;
    root->left = constructSplit(pre, low + 1, i - 1);
    root->right = constructSplit(pre, i, high);
    return root;
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    vector<int> pre = {10, 5, 1, 7, 40, 50};
    TreeNode* root = constructSplit(pre, 0, (int)pre.size() - 1);
    inorder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
