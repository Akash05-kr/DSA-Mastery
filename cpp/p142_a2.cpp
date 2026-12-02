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

int getLen(Node* h) {
    int c = 0;
    for (Node* t = h; t; t = t->next) c++;
    return c;
}

Node* intersectionLenDiff(Node* head1, Node* head2) {
    int l1 = getLen(head1), l2 = getLen(head2);
    while (l1 > l2) { head1 = head1->next; l1--; }
    while (l2 > l1) { head2 = head2->next; l2--; }
    while (head1 != head2) { head1 = head1->next; head2 = head2->next; }
    return head1;
}

int main() {
    Node* common = buildLL({2, 4});
    Node* h1 = new Node(1, new Node(3, new Node(1, common)));
    Node* h2 = new Node(3, common);
    Node* ans = intersectionLenDiff(h1, h2);
    cout << (ans ? ans->data : -1) << "\n";
    return 0;
}
