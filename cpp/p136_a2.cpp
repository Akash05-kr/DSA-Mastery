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

Node* revList(Node* head) {
    Node *prev = nullptr, *cur = head;
    while (cur) {
        Node* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}

bool isPalindrome(Node* head) {
    if (!head || !head->next) return true;
    Node *slow = head, *fast = head;
    while (fast->next && fast->next->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    Node* secondHalf = revList(slow->next);
    Node *first = head, *second = secondHalf;
    bool ok = true;
    while (second != nullptr) {
        if (first->data != second->data) { ok = false; break; }
        first = first->next;
        second = second->next;
    }
    slow->next = revList(secondHalf); // Restore original list
    return ok;
}

int main() {
    cout << isPalindrome(buildLL({1, 2, 3, 2, 1})) << "\n";
    cout << isPalindrome(buildLL({1, 2, 2, 1})) << "\n";
    cout << isPalindrome(buildLL({1, 2, 3})) << "\n";
    return 0;
}
