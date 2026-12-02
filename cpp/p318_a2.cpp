#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int x) : data(x) {}
};
void inorderFix(Node* root, Node*& first, Node*& middle, Node*& last, Node*& prev) {
    if (!root) return;
    inorderFix(root->left, first, middle, last, prev);
    if (prev && root->data < prev->data) {
        if (!first) {
            first = prev;
            middle = root;
        } else {
            last = root;
        }
    }
    prev = root;
    inorderFix(root->right, first, middle, last, prev);
}

void recoverTree(Node* root) {
    Node *first = nullptr, *middle = nullptr, *last = nullptr, *prev = nullptr;
    inorderFix(root, first, middle, last, prev);
    if (first && last) swap(first->data, last->data);
    else if (first && middle) swap(first->data, middle->data);
}

void printInorder(const Node* r) { if (!r) return; printInorder(r->left); cout << r->data << " "; printInorder(r->right); }

int main() {
    // Non-adjacent swap: [1, 6, 3, 2, 7]
    Node a3(3), a6(6), a2(2), a1(1), a7(7);
    a3.left = &a6; a3.right = &a2; a6.left = &a1; a2.right = &a7;
    recoverTree(&a3);
    printInorder(&a3);
    cout << "\n";
    // Adjacent swap: [1, 3, 2, 4]
    Node b3(3), b1(1), b4(4), b2(2);
    b3.left = &b1; b3.right = &b4; b4.left = &b2;
    recoverTree(&b3);
    printInorder(&b3);
    cout << "\n";
    return 0;
}
