#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
int dfsHeight(const Node* root) {
    if (!root) return 0;
    int lh = dfsHeight(root->left);
    if (lh == -1) return -1;
    int rh = dfsHeight(root->right);
    if (rh == -1) return -1;
    if (abs(lh - rh) > 1) return -1;
    return max(lh, rh) + 1;
}

bool isBalanced(const Node* root) {
    return dfsHeight(root) != -1;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << boolalpha << isBalanced(&n1) << "\n";
    Node b1(3), b2(9), b3(20), b4(15), b5(7);
    b1.left = &b2; b1.right = &b3; b3.left = &b4; b3.right = &b5;
    cout << boolalpha << isBalanced(&b1) << "\n";
    return 0;
}
