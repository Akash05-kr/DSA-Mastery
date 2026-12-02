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

Node* removeNthFromEndBrute(Node* head, int n) {
    if (!head || n <= 0) return head;
    int cnt = 0;
    for (Node* t = head; t; t = t->next) cnt++;
    if (n > cnt) return head;
    if (n == cnt) {
        Node* newHead = head->next;
        delete head;
        return newHead;
    }
    int steps = cnt - n - 1;
    Node* cur = head;
    while (steps--) cur = cur->next;
    Node* del = cur->next;
    cur->next = del->next;
    delete del;
    return head;
}

int main() {
    printLL(removeNthFromEndBrute(buildLL({1, 2, 3, 4, 5}), 2));
    printLL(removeNthFromEndBrute(buildLL({1, 2, 3, 4, 5}), 5));
    return 0;
}
