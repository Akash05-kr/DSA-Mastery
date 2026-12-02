#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void inorderK(const TreeNode* root, int& rem, int& ans, bool& found) {
    if (!root || found) return;
    inorderK(root->left, rem, ans, found);
    if (found) return;
    if (--rem == 0) { ans = root->val; found = true; return; }
    inorderK(root->right, rem, ans, found);
}

void revInorderK(const TreeNode* root, int& rem, int& ans, bool& found) {
    if (!root || found) return;
    revInorderK(root->right, rem, ans, found);
    if (found) return;
    if (--rem == 0) { ans = root->val; found = true; return; }
    revInorderK(root->left, rem, ans, found);
}

pair<int, int> kLargesSmall(const TreeNode* root, int k) {
    int rem = k, kthSmall = -1, kthLarge = -1;
    bool found = false;
    inorderK(root, rem, kthSmall, found);
    rem = k; found = false;
    revInorderK(root, rem, kthLarge, found);
    return {kthSmall, kthLarge};
}

int main() {
    TreeNode n3(3), n1(1), n4(4), n2(2);
    n3.left = &n1; n3.right = &n4; n1.right = &n2;
    auto [sm, lg] = kLargesSmall(&n3, 1);
    cout << "[" << sm << ", " << lg << "]\n";
    auto [sm2, lg2] = kLargesSmall(&n3, 2);
    cout << "[" << sm2 << ", " << lg2 << "]\n";
    return 0;
}
