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

Node* removeDuplicatesSortedDLL(Node* head) {
    if (!head || !head->next) return head;
    Node* cur = head;
    while (cur != nullptr && cur->next != nullptr) {
        Node* nxt = cur->next;
        while (nxt != nullptr && nxt->data == cur->data) {
            Node* dup = nxt;
            nxt = nxt->next;
            delete dup;
        }
        cur->next = nxt;
        if (nxt) nxt->prev = cur;
        cur = cur->next;
    }
    return head;
}

int main() {
    printDLL(removeDuplicatesSortedDLL(buildDLL({1, 1, 1, 2, 3, 3, 4})));
    printDLL(removeDuplicatesSortedDLL(buildDLL({5, 5, 5})));
    return 0;
}
