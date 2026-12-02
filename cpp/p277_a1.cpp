#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<vector<int>> preInPostTraversal(Node* root) {
    vector<int> pre, in, post;
    if (!root) return {pre, in, post};
    stack<pair<Node*, int>> st;
    st.push({root, 1});
    while (!st.empty()) {
        auto [node, state] = st.top();
        st.pop();
        if (state == 1) {
            pre.push_back(node->data);
            st.push({node, 2});
            if (node->left) st.push({node->left, 1});
        } else if (state == 2) {
            in.push_back(node->data);
            st.push({node, 3});
            if (node->right) st.push({node->right, 1});
        } else {
            post.push_back(node->data);
        }
    }
    return {pre, in, post};
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = preInPostTraversal(&n1);
    for (int k = 0; k < 3; k++) {
        for (size_t i = 0; i < res[k].size(); i++) cout << (i ? " " : "") << res[k][i];
        cout << "\n";
    }
    return 0;
}
