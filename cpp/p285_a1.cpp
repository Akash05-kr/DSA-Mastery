#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
vector<vector<int>> verticalTraversal(Node* root) {
    vector<vector<int>> ans;
    if (!root) return ans;
    map<int, map<int, multiset<int>>> nodes; // col x -> row y -> sorted multiset
    queue<tuple<Node*, int, int>> q;
    q.push({root, 0, 0});
    while (!q.empty()) {
        auto [node, x, y] = q.front();
        q.pop();
        nodes[x][y].insert(node->data);
        if (node->left) q.push({node->left, x - 1, y + 1});
        if (node->right) q.push({node->right, x + 1, y + 1});
    }
    for (const auto& [x, rows] : nodes) {
        vector<int> col;
        for (const auto& [y, vals] : rows) {
            col.insert(col.end(), vals.begin(), vals.end());
        }
        ans.push_back(move(col));
    }
    return ans;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n10(10), n9(9), n11(11), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n10;
    n3.left = &n9; n3.right = &n11;
    n4.right = &n5; n5.right = &n6;
    for (const auto& v : verticalTraversal(&n1)) {
        cout << "[ ";
        for (int x : v) cout << x << " ";
        cout << "]";
    }
    cout << "\n";
    return 0;
}
