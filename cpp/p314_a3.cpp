#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* constructBound(const vector<int>& pre, int& idx, long long minVal, long long maxVal) {
    if (idx >= (int)pre.size()) return nullptr;
    int key = pre[idx];
    if (key <= minVal || key >= maxVal) return nullptr;
    TreeNode* root = new TreeNode(key);
    idx++;
    root->left = constructBound(pre, idx, minVal, key);
    root->right = constructBound(pre, idx, key, maxVal);
    return root;
}

TreeNode* bstFromPreorder(const vector<int>& pre) {
    int idx = 0;
    return constructBound(pre, idx, LLONG_MIN, LLONG_MAX);
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = bstFromPreorder({10, 5, 1, 7, 40, 50});
    inorder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
