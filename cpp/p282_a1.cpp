#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
bool isIdentical(const Node* p, const Node* q) {
    if (!p && !q) return true;
    if (!p || !q) return false;
    return p->data == q->data && isIdentical(p->left, q->left) && isIdentical(p->right, q->right);
}

int main() {
    Node a1(1), a2(2), a3(3), a4(4); a1.left = &a2; a1.right = &a3; a2.left = &a4;
    Node b1(1), b2(2), b3(3), b4(4); b1.left = &b2; b1.right = &b3; b2.left = &b4;
    Node c1(1), c2(2), c3(3); c1.left = &c2; c1.right = &c3;
    cout << boolalpha << isIdentical(&a1, &b1) << "\n";
    cout << boolalpha << isIdentical(&a1, &c1) << "\n";
    return 0;
}
