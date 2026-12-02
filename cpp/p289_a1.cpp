#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
bool isSymmetricUtil(const Node* leftTree, const Node* rightTree) {
    if (!leftTree || !rightTree) return leftTree == rightTree;
    return leftTree->data == rightTree->data &&
           isSymmetricUtil(leftTree->left, rightTree->right) &&
           isSymmetricUtil(leftTree->right, rightTree->left);
}

bool isSymmetric(const Node* root) {
    if (!root) return true;
    return isSymmetricUtil(root->left, root->right);
}

int main() {
    Node n1(1), n2(2), n3(2), n4(3), n5(4), n6(4), n7(3);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.left = &n6; n3.right = &n7;
    cout << boolalpha << isSymmetric(&n1) << "\n";
    n3.right = nullptr;
    cout << boolalpha << isSymmetric(&n1) << "\n";
    return 0;
}
