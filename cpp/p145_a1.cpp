#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d, Node* n = nullptr, Node* p = nullptr) : data(d), next(n), prev(p) {}
};

Node* buildDLL(const vector<int>& arr) {
    Node* head = nullptr;
    Node* prev = nullptr;
    for (int x : arr) {
        Node* node = new Node(x, nullptr, prev);
        if (!head) head = node;
        if (prev) prev->next = node;
        prev = node;
    }
    return head;
}

void printDLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << cur->data << (cur->next ? " <-> " : "");
    }
    cout << "\n";
}

Node* deleteAllOccurrences(Node* head, int key) {
    Node* cur = head;
    while (cur != nullptr) {
        if (cur->data == key) {
            Node* toDel = cur;
            Node* prevNode = cur->prev;
            Node* nextNode = cur->next;
            if (cur == head) head = nextNode;
            if (prevNode) prevNode->next = nextNode;
            if (nextNode) nextNode->prev = prevNode;
            cur = nextNode;
            delete toDel;
        } else {
            cur = cur->next;
        }
    }
    return head;
}

int main() {
    printDLL(deleteAllOccurrences(buildDLL({10, 4, 10, 10, 6, 10}), 10));
    printDLL(deleteAllOccurrences(buildDLL({5, 5, 5}), 5));
    return 0;
}
