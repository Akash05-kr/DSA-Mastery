#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
string serialize(TreeNode* root) {
    if (!root) return "";
    string s;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        if (!node) {
            s += "#,";
        } else {
            s += to_string(node->val) + ",";
            q.push(node->left);
            q.push(node->right);
        }
    }
    return s;
}

TreeNode* deserialize(const string& data) {
    if (data.empty()) return nullptr;
    stringstream ss(data);
    string str;
    getline(ss, str, ',');
    TreeNode* root = new TreeNode(stoi(str));
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        if (getline(ss, str, ',') && str != "#") {
            node->left = new TreeNode(stoi(str));
            q.push(node->left);
        }
        if (getline(ss, str, ',') && str != "#") {
            node->right = new TreeNode(stoi(str));
            q.push(node->right);
        }
    }
    return root;
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n3.left = &n4; n3.right = &n5;
    string s = serialize(&n1);
    cout << s << "\n";
    TreeNode* rebuilt = deserialize(s);
    inorder(rebuilt);
    cout << "\n";
    deleteTree(rebuilt);
    return 0;
}
