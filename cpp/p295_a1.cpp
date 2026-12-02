#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
void buildParent(TreeNode* root, int target, unordered_map<TreeNode*, TreeNode*>& parent, TreeNode*& start) {
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* cur = q.front();
        q.pop();
        if (cur->val == target) start = cur;
        if (cur->left) { parent[cur->left] = cur; q.push(cur->left); }
        if (cur->right) { parent[cur->right] = cur; q.push(cur->right); }
    }
}

int minTime(TreeNode* root, int target) {
    if (!root) return 0;
    unordered_map<TreeNode*, TreeNode*> parent;
    TreeNode* start = nullptr;
    buildParent(root, target, parent, start);
    if (!start) return 0;
    queue<TreeNode*> q;
    unordered_set<TreeNode*> visited;
    q.push(start);
    visited.insert(start);
    int time = 0;
    while (!q.empty()) {
        int size = (int)q.size();
        bool spread = false;
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front();
            q.pop();
            for (TreeNode* nbr : {node->left, node->right, parent[node]}) {
                if (nbr && !visited.count(nbr)) {
                    visited.insert(nbr);
                    q.push(nbr);
                    spread = true;
                }
            }
        }
        if (spread) time++;
    }
    return time;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3; n2.left = &n4;
    n3.left = &n5; n3.right = &n6; n4.right = &n7;
    cout << minTime(&n1, 1) << "\n";
    cout << minTime(&n1, 7) << "\n";
    return 0;
}
