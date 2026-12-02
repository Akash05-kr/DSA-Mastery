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

Node* sort012(Node* head) {
    if (!head || !head->next) return head;
    Node zeroDummy(0), oneDummy(0), twoDummy(0);
    Node *zero = &zeroDummy, *one = &oneDummy, *two = &twoDummy;
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data == 0) { zero->next = cur; zero = zero->next; }
        else if (cur->data == 1) { one->next = cur; one = one->next; }
        else { two->next = cur; two = two->next; }
    }
    zero->next = oneDummy.next ? oneDummy.next : twoDummy.next;
    one->next = twoDummy.next;
    two->next = nullptr;
    return zeroDummy.next;
}

int main() {
    printLL(sort012(buildLL({1, 2, 0, 1, 0, 2})));
    printLL(sort012(buildLL({0, 2, 0, 2}))); // Missing 1s edge case!
    return 0;
}
