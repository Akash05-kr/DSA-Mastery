#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
int findCeil(const TreeNode* root, int key) {
    int ceilVal = -1;
    while (root != nullptr) {
        if (root->val == key) return root->val;
        if (key > root->val) {
            root = root->right;
        } else {
            ceilVal = root->val; // Valid candidate (>= key); try finding smaller on left
            root = root->left;
        }
    }
    return ceilVal;
}

int main() {
    TreeNode n10(10), n5(5), n15(15), n2(2), n6(6);
    n10.left = &n5; n10.right = &n15; n5.left = &n2; n5.right = &n6;
    cout << findCeil(&n10, 7) << "\n";
    cout << findCeil(&n10, 16) << "\n";
    return 0;
}
