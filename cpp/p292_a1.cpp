#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
int widthOfBinaryTree(TreeNode* root) {
    if (!root) return 0;
    long long maxWidth = 0;
    queue<pair<TreeNode*, long long>> q;
    q.push({root, 0});
    while (!q.empty()) {
        int size = (int)q.size();
        long long minIndex = q.front().second;
        long long first = 0, last = 0;
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front().first;
            long long currIndex = q.front().second - minIndex;
            q.pop();
            if (i == 0) first = currIndex;
            if (i == size - 1) last = currIndex;
            if (node->left) q.push({node->left, 2 * currIndex + 1});
            if (node->right) q.push({node->right, 2 * currIndex + 2});
        }
        maxWidth = max(maxWidth, last - first + 1);
    }
    return (int)maxWidth;
}

int main() {
    TreeNode n1(1), n2(3), n3(2), n4(5), n5(3), n6(9);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.right = &n6;
    cout << widthOfBinaryTree(&n1) << "\n";
    return 0;
}
