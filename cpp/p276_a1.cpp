#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<int> postOrderOneStack(Node* root) {
    vector<int> result;
    stack<Node*> st;
    Node* curr = root;
    Node* lastVisited = nullptr;
    while (curr != nullptr || !st.empty()) {
        if (curr != nullptr) {
            st.push(curr);
            curr = curr->left;
        } else {
            Node* topNode = st.top();
            if (topNode->right != nullptr && lastVisited != topNode->right) {
                curr = topNode->right;
            } else {
                result.push_back(topNode->data);
                lastVisited = topNode;
                st.pop();
            }
        }
    }
    return result;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = postOrderOneStack(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
