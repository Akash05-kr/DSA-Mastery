#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void inorderArr(const TreeNode* root, vector<int>& arr) {
    if (!root) return;
    inorderArr(root->left, arr);
    arr.push_back(root->val);
    inorderArr(root->right, arr);
}

bool isBSTInorder(const TreeNode* root) {
    vector<int> arr;
    inorderArr(root, arr);
    for (int i = 1; i < (int)arr.size(); i++) {
        if (arr[i] <= arr[i - 1]) return false;
    }
    return true;
}

int main() {
    TreeNode n4(4), n2(2), n6(6), n1(1), n3(3);
    n4.left = &n2; n4.right = &n6; n2.left = &n1; n2.right = &n3;
    cout << boolalpha << isBSTInorder(&n4) << "\n";
    return 0;
}
