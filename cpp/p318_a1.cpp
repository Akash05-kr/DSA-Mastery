#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int x) : data(x) {}
};
void findInorder(const Node* root, vector<int>& vals) {
    if (!root) return;
    findInorder(root->left, vals);
    vals.push_back(root->data);
    findInorder(root->right, vals);
}

void writeInorder(Node* root, const vector<int>& vals, int& idx) {
    if (!root) return;
    writeInorder(root->left, vals, idx);
    root->data = vals[idx++];
    writeInorder(root->right, vals, idx);
}

void recoverTreeSort(Node* root) {
    vector<int> vals;
    findInorder(root, vals);
    sort(vals.begin(), vals.end());
    int idx = 0;
    writeInorder(root, vals, idx);
}

void printInorder(const Node* r) { if (!r) return; printInorder(r->left); cout << r->data << " "; printInorder(r->right); }

int main() {
    Node n3(3), n1(1), n4(4), n2(2);
    n3.left = &n1; n3.right = &n4; n4.left = &n2; // Inorder [1,3,2,4] -> swap 3 & 2
    recoverTreeSort(&n3);
    printInorder(&n3);
    cout << "\n";
    return 0;
}
