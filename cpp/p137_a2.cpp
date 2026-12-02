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

Node* segregateEvenOdd(Node* head) {
    if (!head || !head->next) return head;
    Node evenDummy(0), oddDummy(0);
    Node *evenTail = &evenDummy, *oddTail = &oddDummy;
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data % 2 == 0) {
            evenTail->next = cur;
            evenTail = evenTail->next;
        } else {
            oddTail->next = cur;
            oddTail = oddTail->next;
        }
    }
    evenTail->next = oddDummy.next;
    oddTail->next = nullptr;
    return evenDummy.next;
}

int main() {
    printLL(segregateEvenOdd(buildLL({1, 2, 3, 4, 5, 6})));
    printLL(segregateEvenOdd(buildLL({1, 3, 5})));
    return 0;
}
