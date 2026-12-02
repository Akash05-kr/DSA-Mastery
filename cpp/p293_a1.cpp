#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void changeTree(TreeNode* root) {
    if (!root) return;
    int child = 0;
    if (root->left) child += root->left->val;
    if (root->right) child += root->right->val;
    if (child >= root->val) {
        root->val = child;
    } else {
        if (root->left) root->left->val = root->val;
        else if (root->right) root->right->val = root->val;
    }
    changeTree(root->left);
    changeTree(root->right);
    int tot = 0;
    if (root->left) tot += root->left->val;
    if (root->right) tot += root->right->val;
    if (root->left || root->right) root->val = tot;
}

void inorder(const TreeNode* root, vector<int>& out) {
    if (!root) return;
    inorder(root->left, out);
    out.push_back(root->val);
    inorder(root->right, out);
}

int main() {
    TreeNode n50(50), n7(7), n2(2), n3(3), n5(5), n1(1), n30(30);
    n50.left = &n7; n50.right = &n2;
    n7.left = &n3; n7.right = &n5;
    n2.left = &n1; n2.right = &n30;
    changeTree(&n50);
    vector<int> out;
    inorder(&n50, out);
    for (size_t i = 0; i < out.size(); i++) cout << (i ? " " : "") << out[i];
    cout << "\n";
    return 0;
}
