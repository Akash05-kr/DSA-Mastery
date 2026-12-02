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

Node* rotateRight(Node* head, int k) {
    if (!head || !head->next || k <= 0) return head;
    int len = 1;
    Node* tail = head;
    while (tail->next != nullptr) { tail = tail->next; len++; }
    k %= len;
    if (k == 0) return head;
    tail->next = head; // Make circular
    int stepsToNewTail = len - k;
    Node* newTail = head;
    for (int i = 1; i < stepsToNewTail; i++) newTail = newTail->next;
    Node* newHead = newTail->next;
    newTail->next = nullptr;
    return newHead;
}

int main() {
    printLL(rotateRight(buildLL({1, 2, 3, 4, 5}), 2));
    printLL(rotateRight(buildLL({1, 2, 3}), 6));
    return 0;
}
