#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
vector<int> getPreorder(TreeNode* root) {
    vector<int> preorder;
    TreeNode* cur = root;
    while (cur != nullptr) {
        if (cur->left == nullptr) {
            preorder.push_back(cur->val);
            cur = cur->right;
        } else {
            TreeNode* prev = cur->left;
            while (prev->right && prev->right != cur) {
                prev = prev->right;
            }
            if (prev->right == nullptr) {
                preorder.push_back(cur->val); // Preorder: visit BEFORE descending left
                prev->right = cur;
                cur = cur->left;
            } else {
                prev->right = nullptr;
                cur = cur->right;
            }
        }
    }
    return preorder;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n5.right = &n6;
    auto res = getPreorder(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
