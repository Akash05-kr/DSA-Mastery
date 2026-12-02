#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
TreeNode* searchBST(TreeNode* root, int target) {
    while (root != nullptr && root->val != target) {
        root = (target < root->val) ? root->left : root->right;
    }
    return root;
}

int main() {
    TreeNode n4(4), n2(2), n7(7), n1(1), n3(3);
    n4.left = &n2; n4.right = &n7; n2.left = &n1; n2.right = &n3;
    TreeNode* found = searchBST(&n4, 2);
    TreeNode* miss = searchBST(&n4, 5);
    cout << (found ? to_string(found->val) : "null") << "\n";
    cout << (miss ? to_string(miss->val) : "null") << "\n";
    return 0;
}
