#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void pushLeft(const TreeNode* node, stack<const TreeNode*>& st) {
    while (node) { st.push(node); node = node->left; }
}

void pushRight(const TreeNode* node, stack<const TreeNode*>& st) {
    while (node) { st.push(node); node = node->right; }
}

bool findTarget(const TreeNode* root, int k) {
    if (!root) return false;
    stack<const TreeNode*> stL, stR;
    pushLeft(root, stL);
    pushRight(root, stR);
    while (!stL.empty() && !stR.empty()) {
        const TreeNode* leftNode = stL.top();
        const TreeNode* rightNode = stR.top();
        if (leftNode == rightNode) break; // Two different nodes required
        long long sum = (long long)leftNode->val + rightNode->val;
        if (sum == k) return true;
        if (sum < k) {
            stL.pop();
            pushLeft(leftNode->right, stL);
        } else {
            stR.pop();
            pushRight(rightNode->left, stR);
        }
    }
    return false;
}

int main() {
    TreeNode n7(7), n3(3), n15(15), n9(9), n20(20);
    n7.left = &n3; n7.right = &n15; n15.left = &n9; n15.right = &n20;
    cout << boolalpha << findTarget(&n7, 22) << "\n";
    cout << boolalpha << findTarget(&n7, 14) << "\n";
    return 0;
}
