#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};

bool isFull(const TreeNode* r) {
    if (!r) return true;
    if (!r->left && !r->right) return true;
    if (r->left && r->right) return isFull(r->left) && isFull(r->right);
    return false;
}

int checkBalanced(const TreeNode* r) {
    if (!r) return 0;
    int lh = checkBalanced(r->left), rh = checkBalanced(r->right);
    if (lh == -1 || rh == -1 || abs(lh - rh) > 1) return -1;
    return 1 + max(lh, rh);
}

int countNodes(const TreeNode* r) {
    return r ? 1 + countNodes(r->left) + countNodes(r->right) : 0;
}

bool isComplete(const TreeNode* r, int idx, int total) {
    if (!r) return true;
    if (idx >= total) return false;
    return isComplete(r->left, 2 * idx + 1, total) &&
           isComplete(r->right, 2 * idx + 2, total);
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.left = &n6;
    int total = countNodes(&n1);
    cout << "nodes=" << total << " full=" << boolalpha << isFull(&n1)
         << " complete=" << isComplete(&n1, 0, total)
         << " balanced=" << (checkBalanced(&n1) != -1) << "\n";
    return 0;
}
