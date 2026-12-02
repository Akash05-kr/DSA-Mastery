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

Node* reverseDLL(Node* head) {
    if (!head || !head->next) return head;
    Node* cur = head;
    Node* last = nullptr;
    while (cur != nullptr) {
        last = cur->prev;
        cur->prev = cur->next;
        cur->next = last;
        cur = cur->prev;
    }
    return last->prev;
}

int main() {
    Node* head = buildDLL({10, 20, 30, 40});
    head = reverseDLL(head);
    printDLL(head);
    return 0;
}
