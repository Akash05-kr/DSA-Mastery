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

Node* removeNthFromEnd(Node* head, int n) {
    if (!head || n <= 0) return head;
    Node dummy(0, head);
    Node* fast = &dummy;
    Node* slow = &dummy;
    for (int i = 0; i <= n; i++) {
        if (!fast) return head; // N exceeds list length
        fast = fast->next;
    }
    while (fast != nullptr) {
        slow = slow->next;
        fast = fast->next;
    }
    Node* del = slow->next;
    slow->next = del->next;
    delete del;
    return dummy.next;
}

int main() {
    printLL(removeNthFromEnd(buildLL({1, 2, 3, 4, 5}), 2));
    printLL(removeNthFromEnd(buildLL({1, 2, 3, 4, 5}), 5));
    return 0;
}
