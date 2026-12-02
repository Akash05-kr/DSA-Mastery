#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
bool getPath(const TreeNode* root, vector<int>& path, int target) {
    if (!root) return false;
    path.push_back(root->val);
    if (root->val == target) return true;
    if (getPath(root->left, path, target) || getPath(root->right, path, target)) return true;
    path.pop_back();
    return false;
}

vector<int> rootToNodePath(const TreeNode* root, int target) {
    vector<int> path;
    getPath(root, path, target);
    return path;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n7;
    auto path = rootToNodePath(&n1, 7);
    for (size_t i = 0; i < path.size(); i++) cout << (i ? " " : "") << path[i];
    cout << "\n";
    return 0;
}
