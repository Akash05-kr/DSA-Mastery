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

Node* findMiddleBrute(Node* head) {
    if (!head) return nullptr;
    int count = 0;
    for (Node* temp = head; temp; temp = temp->next) count++;
    int mid = count / 2;
    Node* temp = head;
    while (mid--) temp = temp->next;
    return temp;
}

int main() {
    Node* odd = buildLL({1, 2, 3, 4, 5});
    Node* even = buildLL({1, 2, 3, 4, 5, 6});
    cout << findMiddleBrute(odd)->data << "\n";
    cout << findMiddleBrute(even)->data << "\n";
    return 0;
}
