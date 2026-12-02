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

Node* getKthNode(Node* cur, int k) {
    k -= 1;
    while (cur != nullptr && k > 0) { cur = cur->next; k--; }
    return cur;
}

Node* reverseSegment(Node* head) {
    Node *prev = nullptr, *cur = head;
    while (cur) { Node* nxt = cur->next; cur->next = prev; prev = cur; cur = nxt; }
    return prev;
}

Node* reverseKGroup(Node* head, int k) {
    if (!head || k <= 1) return head;
    Node* temp = head;
    Node* prevLast = nullptr;
    while (temp != nullptr) {
        Node* kth = getKthNode(temp, k);
        if (kth == nullptr) {
            if (prevLast) prevLast->next = temp;
            break;
        }
        Node* nextGroup = kth->next;
        kth->next = nullptr;
        Node* revHead = reverseSegment(temp);
        if (temp == head) head = revHead;
        else prevLast->next = revHead;
        prevLast = temp; // temp became tail of reversed group
        temp = nextGroup;
    }
    return head;
}

int main() {
    printLL(reverseKGroup(buildLL({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}), 3));
    printLL(reverseKGroup(buildLL({1, 2, 3, 4, 5}), 1));
    return 0;
}
