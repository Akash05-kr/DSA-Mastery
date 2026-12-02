#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void inorder(const TreeNode* r, vector<int>& arr) {
    if (!r) return;
    inorder(r->left, arr);
    arr.push_back(r->val);
    inorder(r->right, arr);
}

pair<int, int> findPreSucBrute(const TreeNode* root, int key) {
    vector<int> arr;
    inorder(root, arr);
    int pre = -1, suc = -1;
    for (int x : arr) {
        if (x < key) pre = x;
        else if (x > key) { suc = x; break; }
    }
    return {pre, suc};
}

int main() {
    TreeNode n5(5), n3(3), n8(8), n2(2), n4(4), n7(7), n9(9);
    n5.left = &n3; n5.right = &n8;
    n3.left = &n2; n3.right = &n4;
    n8.left = &n7; n8.right = &n9;
    auto [p1, s1] = findPreSucBrute(&n5, 8);
    cout << p1 << " " << s1 << "\n";
    return 0;
}
