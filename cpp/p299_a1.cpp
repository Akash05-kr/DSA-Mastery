#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* build(const vector<int>& inorder, int inStart, int inEnd,
                const vector<int>& postorder, int postStart, int postEnd,
                unordered_map<int, int>& inMap) {
    if (inStart > inEnd || postStart > postEnd) return nullptr;
    TreeNode* root = new TreeNode(postorder[postEnd]);
    int inRoot = inMap[root->val];
    int leftSize = inRoot - inStart;
    root->left = build(inorder, inStart, inRoot - 1,
                       postorder, postStart, postStart + leftSize - 1, inMap);
    root->right = build(inorder, inRoot + 1, inEnd,
                        postorder, postStart + leftSize, postEnd - 1, inMap);
    return root;
}

TreeNode* buildTree(const vector<int>& inorder, const vector<int>& postorder) {
    unordered_map<int, int> inMap;
    for (int i = 0; i < (int)inorder.size(); i++) inMap[inorder[i]] = i;
    return build(inorder, 0, (int)inorder.size() - 1,
                 postorder, 0, (int)postorder.size() - 1, inMap);
}

void printInorder(const TreeNode* r) { if (!r) return; printInorder(r->left); cout << r->val << " "; printInorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = buildTree({40, 20, 50, 10, 60, 30}, {40, 50, 20, 60, 30, 10});
    printInorder(root);
    cout << "\n";
    deleteTree(root);
    return 0;
}
