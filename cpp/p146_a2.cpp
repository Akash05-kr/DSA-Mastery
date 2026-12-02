#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d, Node* n = nullptr, Node* p = nullptr) : data(d), next(n), prev(p) {}
};

Node* buildDLL(const vector<int>& arr) {
    Node* head = nullptr;
    Node* prev = nullptr;
    for (int x : arr) {
        Node* node = new Node(x, nullptr, prev);
        if (!head) head = node;
        if (prev) prev->next = node;
        prev = node;
    }
    return head;
}

void printDLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << cur->data << (cur->next ? " <-> " : "");
    }
    cout << "\n";
}

vector<pair<int, int>> findPairsWithSum(Node* head, int target) {
    vector<pair<int, int>> ans;
    if (!head || !head->next) return ans;
    Node* left = head;
    Node* right = head;
    while (right->next != nullptr) right = right->next;
    while (left != right && right->next != left) {
        long long sum = (long long)left->data + right->data;
        if (sum == target) {
            ans.push_back({left->data, right->data});
            left = left->next;
            right = right->prev;
        } else if (sum < target) {
            left = left->next;
        } else {
            right = right->prev;
        }
    }
    return ans;
}

int main() {
    auto res = findPairsWithSum(buildDLL({1, 2, 4, 5, 6, 8, 9}), 7);
    for (auto& p : res) cout << "(" << p.first << "," << p.second << ") ";
    cout << "\n";
    return 0;
}
