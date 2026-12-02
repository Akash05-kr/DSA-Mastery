#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
int floorInBST(const TreeNode* root, int key) {
    int floorVal = -1;
    while (root != nullptr) {
        if (root->val == key) return root->val;
        if (key > root->val) {
            floorVal = root->val; // Valid candidate (<= key); try finding larger on right
            root = root->right;
        } else {
            root = root->left;
        }
    }
    return floorVal;
}

int main() {
    TreeNode n10(10), n5(5), n13(13), n3(3), n6(6), n9(9);
    n10.left = &n5; n10.right = &n13; n5.left = &n3; n5.right = &n6; n6.right = &n9;
    cout << floorInBST(&n10, 8) << "\n";
    cout << floorInBST(&n10, 2) << "\n";
    return 0;
}
