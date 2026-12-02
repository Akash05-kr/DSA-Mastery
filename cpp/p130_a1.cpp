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

Node* reverseDLLStack(Node* head) {
    if (!head) return nullptr;
    stack<int> st;
    for (Node* cur = head; cur; cur = cur->next) st.push(cur->data);
    for (Node* cur = head; cur; cur = cur->next) {
        cur->data = st.top();
        st.pop();
    }
    return head;
}

int main() {
    Node* head = buildDLL({10, 20, 30, 40});
    head = reverseDLLStack(head);
    printDLL(head);
    return 0;
}
