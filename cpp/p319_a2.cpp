#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int data;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int val) : data(val) {}
};

struct NodeValue {
    long long minNode, maxNode;
    int maxSize;
};

NodeValue helper(const TreeNode* node) {
    if (!node) return {LLONG_MAX, LLONG_MIN, 0};
    NodeValue left = helper(node->left);
    NodeValue right = helper(node->right);
    if (left.maxNode < node->data && node->data < right.minNode) {
        return {
            min((long long)node->data, left.minNode),
            max((long long)node->data, right.maxNode),
            left.maxSize + right.maxSize + 1
        };
    }
    return {LLONG_MIN, LLONG_MAX, max(left.maxSize, right.maxSize)};
}

int largestBST(const TreeNode* root) {
    return helper(root).maxSize;
}

int main() {
    TreeNode n20(20), n15(15), n40(40), n14(14), n18(18), n30(30), n60(60), n17(17), n16(16), n19(19), n50(50);
    n20.left = &n15; n20.right = &n40;
    n15.left = &n14; n15.right = &n18; n14.right = &n17;
    n18.left = &n16; n18.right = &n19;
    n40.left = &n30; n40.right = &n60; n60.left = &n50;
    cout << largestBST(&n20) << "\n";
    return 0;
}
