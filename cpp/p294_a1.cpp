#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void buildParent(TreeNode* root, unordered_map<TreeNode*, TreeNode*>& parentMap) {
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        if (node->left) {
            parentMap[node->left] = node;
            q.push(node->left);
        }
        if (node->right) {
            parentMap[node->right] = node;
            q.push(node->right);
        }
    }
}

vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
    if (!root || !target || k < 0) return {};
    unordered_map<TreeNode*, TreeNode*> parentMap;
    buildParent(root, parentMap);
    queue<TreeNode*> q;
    unordered_set<TreeNode*> visited;
    q.push(target);
    visited.insert(target);
    int level = 0;
    while (!q.empty()) {
        int size = (int)q.size();
        if (level == k) break;
        level++;
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front();
            q.pop();
            if (node->left && !visited.count(node->left)) {
                visited.insert(node->left);
                q.push(node->left);
            }
            if (node->right && !visited.count(node->right)) {
                visited.insert(node->right);
                q.push(node->right);
            }
            if (parentMap.count(node) && !visited.count(parentMap[node])) {
                visited.insert(parentMap[node]);
                q.push(parentMap[node]);
            }
        }
    }
    vector<int> ans;
    while (!q.empty()) {
        ans.push_back(q.front()->val);
        q.pop();
    }
    return ans;
}

int main() {
    TreeNode n3(3), n5(5), n1(1), n6(6), n2(2), n7(7), n4(4), n0(0), n8(8);
    n3.left = &n5; n3.right = &n1; n5.left = &n6; n5.right = &n2;
    n2.left = &n7; n2.right = &n4; n1.left = &n0; n1.right = &n8;
    auto res = distanceK(&n3, &n5, 2);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
