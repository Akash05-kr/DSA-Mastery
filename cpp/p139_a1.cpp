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

Node* deleteMiddleBrute(Node* head) {
    if (!head || !head->next) {
        delete head;
        return nullptr;
    }
    int n = 0;
    for (Node* t = head; t; t = t->next) n++;
    Node* prev = head;
    for (int i = 1; i < n / 2; i++) prev = prev->next;
    Node* mid = prev->next;
    prev->next = mid->next;
    delete mid;
    return head;
}

int main() {
    printLL(deleteMiddleBrute(buildLL({1, 3, 4, 7, 1, 2, 6})));
    return 0;
}
