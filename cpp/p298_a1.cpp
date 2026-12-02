#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* build(const vector<int>& preorder, int preStart, int preEnd,
                const vector<int>& inorder, int inStart, int inEnd,
                unordered_map<int, int>& inMap) {
    if (preStart > preEnd || inStart > inEnd) return nullptr;
    TreeNode* root = new TreeNode(preorder[preStart]);
    int inRoot = inMap[root->val];
    int leftSize = inRoot - inStart;
    root->left = build(preorder, preStart + 1, preStart + leftSize,
                       inorder, inStart, inRoot - 1, inMap);
    root->right = build(preorder, preStart + leftSize + 1, preEnd,
                        inorder, inRoot + 1, inEnd, inMap);
    return root;
}

TreeNode* buildTree(const vector<int>& preorder, const vector<int>& inorder) {
    unordered_map<int, int> inMap;
    for (int i = 0; i < (int)inorder.size(); i++) inMap[inorder[i]] = i;
    return build(preorder, 0, (int)preorder.size() - 1,
                 inorder, 0, (int)inorder.size() - 1, inMap);
}

void printInorder(const TreeNode* r) { if (!r) return; printInorder(r->left); cout << r->val << " "; printInorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = buildTree({3, 9, 20, 15, 7}, {9, 3, 15, 20, 7});
    printInorder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
