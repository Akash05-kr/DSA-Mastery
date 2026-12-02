#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int data;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int val) : data(val) {}
};

bool isBst(const TreeNode* r, long long mn, long long mx) {
    if (!r) return true;
    if (r->data <= mn || r->data >= mx) return false;
    return isBst(r->left, mn, r->data) && isBst(r->right, r->data, mx);
}

int countNodes(const TreeNode* r) {
    return r ? 1 + countNodes(r->left) + countNodes(r->right) : 0;
}

int largestBstBrute(const TreeNode* root) {
    if (!root) return 0;
    if (isBst(root, LLONG_MIN, LLONG_MAX)) return countNodes(root);
    return max(largestBstBrute(root->left), largestBstBrute(root->right));
}

int main() {
    TreeNode n20(20), n15(15), n40(40), n14(14), n18(18), n30(30), n60(60), n17(17), n16(16), n19(19), n50(50);
    n20.left = &n15; n20.right = &n40;
    n15.left = &n14; n15.right = &n18; n14.right = &n17;
    n18.left = &n16; n18.right = &n19;
    n40.left = &n30; n40.right = &n60; n60.left = &n50;
    cout << largestBstBrute(&n20) << "\n";
    return 0;
}
