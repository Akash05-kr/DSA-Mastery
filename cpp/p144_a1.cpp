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

Node* addTwoNumbers(Node* l1, Node* l2) {
    Node dummy(0);
    Node* cur = &dummy;
    int carry = 0;
    while (l1 != nullptr || l2 != nullptr || carry != 0) {
        int sum = carry;
        if (l1) { sum += l1->data; l1 = l1->next; }
        if (l2) { sum += l2->data; l2 = l2->next; }
        carry = sum / 10;
        cur->next = new Node(sum % 10);
        cur = cur->next;
    }
    return dummy.next;
}

int main() {
    printLL(addTwoNumbers(buildLL({2, 4, 3}), buildLL({5, 6, 4})));
    printLL(addTwoNumbers(buildLL({9, 9, 9}), buildLL({1})));
    return 0;
}
