#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
int getHeight(const Node* root) {
    if (!root) return 0;
    return 1 + max(getHeight(root->left), getHeight(root->right));
}

bool isBalancedBrute(const Node* root) {
    if (!root) return true;
    int lh = getHeight(root->left);
    int rh = getHeight(root->right);
    return abs(lh - rh) <= 1 && isBalancedBrute(root->left) && isBalancedBrute(root->right);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << boolalpha << isBalancedBrute(&n1) << "\n";
    return 0;
}
