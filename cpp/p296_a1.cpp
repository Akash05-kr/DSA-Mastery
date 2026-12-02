#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void countDfs(const TreeNode* root, int& count) {
    if (!root) return;
    count++;
    countDfs(root->left, count);
    countDfs(root->right, count);
}

int countNodesBrute(const TreeNode* root) {
    int count = 0;
    countDfs(root, count);
    return count;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n3.left = &n6;
    cout << countNodesBrute(&n1) << "\n";
    return 0;
}
