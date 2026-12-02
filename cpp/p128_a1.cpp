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

Node* insertAtTailDLL(Node* head, int k) {
    Node* newNode = new Node(k);
    if (!head) return newNode;
    Node* tail = head;
    while (tail->next != nullptr) tail = tail->next;
    tail->next = newNode;
    newNode->prev = tail;
    return head;
}

int main() {
    Node* head = buildDLL({1, 2, 3, 4});
    head = insertAtTailDLL(head, 5);
    printDLL(head);
    Node* empty = insertAtTailDLL(nullptr, 99);
    printDLL(empty);
    return 0;
}
