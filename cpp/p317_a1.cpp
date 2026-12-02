#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void inorderTraversal(const TreeNode* root, vector<int>& vals) {
    if (!root) return;
    inorderTraversal(root->left, vals);
    vals.push_back(root->val);
    inorderTraversal(root->right, vals);
}

bool findTargetBrute(const TreeNode* root, int k) {
    vector<int> vals;
    inorderTraversal(root, vals);
    int l = 0, r = (int)vals.size() - 1;
    while (l < r) {
        long long sum = (long long)vals[l] + vals[r];
        if (sum == k) return true;
        if (sum < k) l++;
        else r--;
    }
    return false;
}

int main() {
    TreeNode n5(5), n3(3), n6(6), n2(2), n4(4), n7(7);
    n5.left = &n3; n5.right = &n6; n3.left = &n2; n3.right = &n4; n6.right = &n7;
    cout << boolalpha << findTargetBrute(&n5, 9) << "\n";
    return 0;
}
