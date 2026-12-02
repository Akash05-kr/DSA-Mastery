#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void flattenStack(TreeNode* root) {
    if (!root) return;
    stack<TreeNode*> st;
    st.push(root);
    while (!st.empty()) {
        TreeNode* cur = st.top();
        st.pop();
        if (cur->right) st.push(cur->right);
        if (cur->left) st.push(cur->left);
        if (!st.empty()) cur->right = st.top();
        cur->left = nullptr;
    }
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n5; n2.left = &n3; n2.right = &n4; n5.right = &n6;
    flattenStack(&n1);
    for (TreeNode* p = &n1; p; p = p->right) cout << p->val << (p->right ? " " : "");
    cout << "\n";
    return 0;
}
