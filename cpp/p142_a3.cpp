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

Node* getIntersectionNode(Node* head1, Node* head2) {
    Node *d1 = head1, *d2 = head2;
    while (d1 != d2) {
        d1 = (d1 == nullptr) ? head2 : d1->next;
        d2 = (d2 == nullptr) ? head1 : d2->next;
    }
    return d1;
}

int main() {
    Node* common = buildLL({2, 4});
    Node* h1 = new Node(1, new Node(3, new Node(1, common)));
    Node* h2 = new Node(3, common);
    Node* ans = getIntersectionNode(h1, h2);
    cout << (ans ? ans->data : -1) << "\n";
    cout << (getIntersectionNode(buildLL({1, 2}), buildLL({3, 4})) ? 1 : -1) << "\n";
    return 0;
}
