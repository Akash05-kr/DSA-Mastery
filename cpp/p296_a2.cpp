#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
int leftHeight(const TreeNode* node) {
    int h = 0;
    while (node) { h++; node = node->left; }
    return h;
}

int rightHeight(const TreeNode* node) {
    int h = 0;
    while (node) { h++; node = node->right; }
    return h;
}

int countNodes(const TreeNode* root) {
    if (!root) return 0;
    int lh = leftHeight(root);
    int rh = rightHeight(root);
    if (lh == rh) return (int)((1ULL << lh) - 1);
    return 1 + countNodes(root->left) + countNodes(root->right);
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n3.left = &n6;
    cout << countNodes(&n1) << "\n";
    return 0;
}
