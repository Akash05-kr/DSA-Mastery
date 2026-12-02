#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int d, Node* n = nullptr) : data(d), next(n) {}
};

Node* buildLL(const vector<int>& arr) {
    Node dummy(0);
    Node* tail = &dummy;
    for (int x : arr) { tail->next = new Node(x); tail = tail->next; }
    return dummy.next;
}

void printLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << cur->data << (cur->next ? " -> " : "");
    }
    cout << "\n";
}

Node* insertAtHead(Node* head, int newData) {
    return new Node(newData, head);
}

int main() {
    Node* head = buildLL({2, 3});
    cout << "Before: "; printLL(head);
    head = insertAtHead(head, 1);
    cout << "After:  "; printLL(head);
    return 0;
}
