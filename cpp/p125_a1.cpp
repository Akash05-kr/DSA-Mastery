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

int lengthOfLinkedList(Node* head) {
    int cnt = 0;
    for (Node* temp = head; temp != nullptr; temp = temp->next) cnt++;
    return cnt;
}

int main() {
    Node* head = buildLL({2, 5, 8, 7});
    cout << lengthOfLinkedList(head) << "\n";
    cout << lengthOfLinkedList(nullptr) << "\n";
    return 0;
}
