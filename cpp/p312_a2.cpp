#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
bool checkRange(const TreeNode* root, long long minVal, long long maxVal) {
    if (!root) return true;
    if (root->val <= minVal || root->val >= maxVal) return false;
    return checkRange(root->left, minVal, root->val) &&
           checkRange(root->right, root->val, maxVal);
}

bool isValidBST(const TreeNode* root) {
    return checkRange(root, LLONG_MIN, LLONG_MAX);
}

int main() {
    TreeNode b4(4), b2(2), b6(6), b1(1), b3(3);
    b4.left = &b2; b4.right = &b6; b2.left = &b1; b2.right = &b3;
    cout << boolalpha << isValidBST(&b4) << "\n";
    TreeNode w5(5), w2(2), w4(4);
    w5.left = &w2; w5.right = &w4;
    cout << boolalpha << isValidBST(&w5) << "\n";
    TreeNode edge(INT_MAX);
    cout << boolalpha << isValidBST(&edge) << "\n";
    return 0;
}
