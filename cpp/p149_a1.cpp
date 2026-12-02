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

Node* rotateRightBrute(Node* head, int k) {
    if (!head || !head->next || k <= 0) return head;
    int len = 0;
    for (Node* t = head; t; t = t->next) len++;
    k %= len;
    while (k--) {
        Node* temp = head;
        while (temp->next->next != nullptr) temp = temp->next;
        Node* end = temp->next;
        temp->next = nullptr;
        end->next = head;
        head = end;
    }
    return head;
}

int main() {
    printLL(rotateRightBrute(buildLL({1, 2, 3, 4, 5}), 2));
    return 0;
}
