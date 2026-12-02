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

int main() {
    vector<int> arr = {10, 20, 30, 40};
    Node* head = buildDLL(arr);
    cout << "Forward:  "; printDLL(head);
    Node* tail = head;
    while (tail && tail->next) tail = tail->next;
    cout << "Backward: ";
    for (Node* cur = tail; cur; cur = cur->prev) {
        cout << cur->data << (cur->prev ? " <-> " : "");
    }
    cout << "\n";
    return 0;
}
