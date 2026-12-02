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

bool isPalindromeStack(Node* head) {
    stack<int> st;
    for (Node* t = head; t; t = t->next) st.push(t->data);
    for (Node* t = head; t; t = t->next) {
        if (t->data != st.top()) return false;
        st.pop();
    }
    return true;
}

int main() {
    cout << isPalindromeStack(buildLL({1, 2, 3, 2, 1})) << "\n";
    cout << isPalindromeStack(buildLL({1, 2, 3})) << "\n";
    return 0;
}
