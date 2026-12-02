#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int x) : data(x) {}
};
void inorder(const Node* root, vector<int>& arr) {
    if (!root) return;
    inorder(root->left, arr);
    arr.push_back(root->data);
    inorder(root->right, arr);
}

vector<int> mergeArrays(const vector<int>& a, const vector<int>& b) {
    vector<int> res;
    res.reserve(a.size() + b.size());
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] < b[j]) res.push_back(a[i++]);
        else res.push_back(b[j++]);
    }
    while (i < a.size()) res.push_back(a[i++]);
    while (j < b.size()) res.push_back(b[j++]);
    return res;
}

vector<int> mergeBSTs(const Node* r1, const Node* r2) {
    vector<int> a, b;
    inorder(r1, a);
    inorder(r2, b);
    return mergeArrays(a, b);
}

int main() {
    Node a3(3), a1(1), a5(5); a3.left = &a1; a3.right = &a5;
    Node b4(4), b2(2), b6(6); b4.left = &b2; b4.right = &b6;
    auto res = mergeBSTs(&a3, &b4);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
