#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
vector<int> getInorder(TreeNode* root) {
    vector<int> inorder;
    TreeNode* cur = root;
    while (cur != nullptr) {
        if (cur->left == nullptr) {
            inorder.push_back(cur->val);
            cur = cur->right;
        } else {
            TreeNode* prev = cur->left;
            while (prev->right && prev->right != cur) {
                prev = prev->right;
            }
            if (prev->right == nullptr) {
                prev->right = cur;
                cur = cur->left;
            } else {
                prev->right = nullptr;
                inorder.push_back(cur->val); // Inorder: emit AFTER left subtree finishes
                cur = cur->right;
            }
        }
    }
    return inorder;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n5.right = &n6;
    auto res = getInorder(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
