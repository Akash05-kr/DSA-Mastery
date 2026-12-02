#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
pair<int, int> findPreSucSinglePass(const TreeNode* root, int key) {
    const TreeNode* pre = nullptr;
    const TreeNode* suc = nullptr;
    const TreeNode* cur = root;
    while (cur) {
        if (cur->val == key) {
            // Fixed PDF omission: descend subtrees to find tighter child pre/suc!
            if (cur->left) {
                const TreeNode* p = cur->left;
                while (p->right) p = p->right;
                pre = p;
            }
            if (cur->right) {
                const TreeNode* s = cur->right;
                while (s->left) s = s->left;
                suc = s;
            }
            break;
        } else if (cur->val > key) {
            suc = cur;
            cur = cur->left;
        } else {
            pre = cur;
            cur = cur->right;
        }
    }
    return {pre ? pre->val : -1, suc ? suc->val : -1};
}

int main() {
    TreeNode n5(5), n3(3), n8(8), n2(2), n4(4), n7(7), n9(9);
    n5.left = &n3; n5.right = &n8;
    n3.left = &n2; n3.right = &n4;
    n8.left = &n7; n8.right = &n9;
    auto [p1, s1] = findPreSucSinglePass(&n5, 8);
    auto [p2, s2] = findPreSucSinglePass(&n5, 5);
    auto [p3, s3] = findPreSucSinglePass(&n5, 6);
    cout << p1 << " " << s1 << "\n";
    cout << p2 << " " << s2 << "\n";
    cout << p3 << " " << s3 << "\n";
    return 0;
}
