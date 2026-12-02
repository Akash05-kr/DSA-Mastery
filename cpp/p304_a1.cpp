#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
bool isValidBstRange(const TreeNode* root, long long mn, long long mx) {
    if (!root) return true;
    if (root->val <= mn || root->val >= mx) return false;
    return isValidBstRange(root->left, mn, root->val) &&
           isValidBstRange(root->right, root->val, mx);
}

int main() {
    TreeNode n8(8), n5(5), n12(12), n4(4), n7(7), n10(10), n14(14);
    n8.left = &n5; n8.right = &n12;
    n5.left = &n4; n5.right = &n7;
    n12.left = &n10; n12.right = &n14;
    cout << boolalpha << isValidBstRange(&n8, LLONG_MIN, LLONG_MAX) << "\n";
    return 0;
}
