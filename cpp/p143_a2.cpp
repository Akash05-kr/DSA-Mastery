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

Node* revForAdd(Node* head) {
    Node *prev = nullptr, *cur = head;
    while (cur) { Node* nxt = cur->next; cur->next = prev; prev = cur; cur = nxt; }
    return prev;
}

Node* addOneIterative(Node* head) {
    if (!head) return new Node(1);
    head = revForAdd(head);
    int carry = 1;
    Node* cur = head;
    while (cur && carry) {
        int sum = cur->data + carry;
        cur->data = sum % 10;
        carry = sum / 10;
        if (carry && !cur->next) {
            cur->next = new Node(1);
            carry = 0;
        }
        cur = cur->next;
    }
    return revForAdd(head);
}

int main() {
    printLL(addOneIterative(buildLL({1, 5, 9})));
    printLL(addOneIterative(buildLL({9, 9, 9})));
    return 0;
}
