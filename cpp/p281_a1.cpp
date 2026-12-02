#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};

int dfs(const TreeNode* node, int& maxSum) {
    if (!node) return 0;
    int left = max(0, dfs(node->left, maxSum));
    int right = max(0, dfs(node->right, maxSum));
    maxSum = max(maxSum, left + right + node->val);
    return max(left, right) + node->val;
}

int maxPathSum(const TreeNode* root) {
    int maxSum = INT_MIN;
    dfs(root, maxSum);
    return maxSum;
}

int main() {
    TreeNode r1(-10), r2(9), r3(20), r4(15), r5(7);
    r1.left = &r2; r1.right = &r3; r3.left = &r4; r3.right = &r5;
    cout << maxPathSum(&r1) << "\n";
    TreeNode neg(-3);
    cout << maxPathSum(&neg) << "\n";
    return 0;
}
