#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int x) : data(x) {}
};
Node* lcaBstRec(Node* root, const Node* n1, const Node* n2) {
    if (!root) return nullptr;
    if (root->data > n1->data && root->data > n2->data) return lcaBstRec(root->left, n1, n2);
    if (root->data < n1->data && root->data < n2->data) return lcaBstRec(root->right, n1, n2);
    return root;
}

int main() {
    Node n8(8), n4(4), n12(12), n10(10), n14(14);
    n8.left = &n4; n8.right = &n12; n12.left = &n10; n12.right = &n14;
    cout << lcaBstRec(&n8, &n4, &n14)->data << "\n";
    cout << lcaBstRec(&n8, &n10, &n14)->data << "\n";
    return 0;
}
