#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int x) : data(x) {}
};
void collectAll(const Node* root, vector<int>& arr) {
    if (!root) return;
    collectAll(root->left, arr);
    arr.push_back(root->data);
    collectAll(root->right, arr);
}

vector<int> mergeBSTsBrute(const Node* r1, const Node* r2) {
    vector<int> arr;
    collectAll(r1, arr);
    collectAll(r2, arr);
    sort(arr.begin(), arr.end());
    return arr;
}

int main() {
    Node a2(2), a1(1), a4(4); a2.left = &a1; a2.right = &a4;
    Node b3(3), b0(0), b5(5); b3.left = &b0; b3.right = &b5;
    auto res = mergeBSTsBrute(&a2, &b3);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
