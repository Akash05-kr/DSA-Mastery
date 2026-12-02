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

Node* deleteTail(Node* head) {
    if (!head) return nullptr;
    if (!head->next) {
        delete head;
        return nullptr;
    }
    Node* temp = head;
    while (temp->next->next != nullptr) temp = temp->next;
    delete temp->next;
    temp->next = nullptr;
    return head;
}

int main() {
    Node* head = buildLL({12, 5, 8, 7});
    head = deleteTail(head);
    printLL(head);
    Node* single = buildLL({42});
    single = deleteTail(single);
    cout << (single ? "Non-empty" : "Empty") << "\n";
    return 0;
}
