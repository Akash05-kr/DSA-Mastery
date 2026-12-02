#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<int> leftViewBFS(Node* root) {
    vector<int> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        int size = (int)q.size();
        for (int i = 0; i < size; i++) {
            Node* node = q.front();
            q.pop();
            if (i == 0) res.push_back(node->data);
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
    }
    return res;
}

vector<int> rightViewBFS(Node* root) {
    vector<int> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        int size = (int)q.size();
        for (int i = 0; i < size; i++) {
            Node* node = q.front();
            q.pop();
            if (i == size - 1) res.push_back(node->data);
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.right = &n4; n4.left = &n5;
    auto lv = leftViewBFS(&n1), rv = rightViewBFS(&n1);
    for (size_t i = 0; i < lv.size(); i++) cout << (i ? " " : "") << lv[i];
    cout << "\n";
    for (size_t i = 0; i < rv.size(); i++) cout << (i ? " " : "") << rv[i];
    cout << "\n";
    return 0;
}
