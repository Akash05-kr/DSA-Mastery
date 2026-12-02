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

Node* deleteMiddle(Node* head) {
    if (!head || !head->next) {
        delete head;
        return nullptr;
    }
    Node* slow = head;
    Node* fast = head->next->next;
    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;
    }
    Node* mid = slow->next;
    slow->next = mid->next;
    delete mid;
    return head;
}

int main() {
    printLL(deleteMiddle(buildLL({1, 3, 4, 7, 1, 2, 6})));
    printLL(deleteMiddle(buildLL({1, 2, 3, 4})));
    return 0;
}
