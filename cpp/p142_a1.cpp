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

Node* intersectionHash(Node* head1, Node* head2) {
    unordered_set<Node*> seen;
    for (Node* t = head1; t; t = t->next) seen.insert(t);
    for (Node* t = head2; t; t = t->next) if (seen.count(t)) return t;
    return nullptr;
}

int main() {
    Node* common = buildLL({2, 4});
    Node* h1 = new Node(1, new Node(3, new Node(1, common)));
    Node* h2 = new Node(3, common);
    Node* ans = intersectionHash(h1, h2);
    cout << (ans ? ans->data : -1) << "\n";
    return 0;
}
