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

Node* sortLLBrute(Node* head) {
    vector<int> vals;
    for (Node* t = head; t; t = t->next) vals.push_back(t->data);
    sort(vals.begin(), vals.end());
    int idx = 0;
    for (Node* t = head; t; t = t->next) t->data = vals[idx++];
    return head;
}

int main() {
    printLL(sortLLBrute(buildLL({3, 2, 5, 4, 1})));
    return 0;
}
