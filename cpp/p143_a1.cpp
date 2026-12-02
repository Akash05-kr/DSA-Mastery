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

int addOneCarry(Node* node) {
    if (!node) return 1;
    int carry = addOneCarry(node->next);
    int sum = node->data + carry;
    node->data = sum % 10;
    return sum / 10;
}

Node* addOneRecursive(Node* head) {
    int carry = addOneCarry(head);
    if (carry) return new Node(carry, head);
    return head;
}

int main() {
    printLL(addOneRecursive(buildLL({1, 5, 9})));
    printLL(addOneRecursive(buildLL({9, 9, 9})));
    return 0;
}
