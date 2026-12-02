#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void flattenHelper(TreeNode* root, TreeNode*& prev) {
    if (!root) return;
    flattenHelper(root->right, prev);
    flattenHelper(root->left, prev);
    root->right = prev;
    root->left = nullptr;
    prev = root;
}

void flattenRec(TreeNode* root) {
    TreeNode* prev = nullptr;
    flattenHelper(root, prev);
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n5; n2.left = &n3; n2.right = &n4; n5.right = &n6;
    flattenRec(&n1);
    for (TreeNode* p = &n1; p; p = p->right) cout << p->val << (p->right ? " " : "");
    cout << "\n";
    return 0;
}
