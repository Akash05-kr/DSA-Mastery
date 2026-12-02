#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node* random;
    Node(int x) : data(x), next(nullptr), random(nullptr) {}
};

void printRandomLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << "[" << cur->data << ", rand=";
        if (cur->random) cout << cur->random->data;
        else cout << "null";
        cout << "]" << (cur->next ? " -> " : "");
    }
    cout << "\n";
}

Node* buildRandomSample() {
    Node* head = new Node(7);
    head->next = new Node(14);
    head->next->next = new Node(21);
    head->next->next->next = new Node(28);
    head->random = head->next->next;
    head->next->random = head;
    head->next->next->random = head->next->next->next;
    head->next->next->next->random = head->next;
    return head;
}

Node* cloneRandomOptimal(Node* head) {
    if (!head) return nullptr;
    // 1. Interleave copy nodes immediately after each original node
    for (Node* cur = head; cur != nullptr; ) {
        Node* nxt = cur->next;
        Node* copy = new Node(cur->data);
        copy->next = nxt;
        cur->next = copy;
        cur = nxt;
    }
    // 2. Wire random pointers of copied nodes via cur->random->next
    for (Node* cur = head; cur != nullptr; cur = cur->next->next) {
        Node* copy = cur->next;
        copy->random = cur->random ? cur->random->next : nullptr;
    }
    // 3. Separate copied list and restore original next pointers
    Node dummy(0);
    Node* res = &dummy;
    for (Node* cur = head; cur != nullptr; ) {
        Node* copy = cur->next;
        cur->next = copy->next;
        res->next = copy;
        res = res->next;
        cur = cur->next;
    }
    return dummy.next;
}

int main() {
    Node* orig = buildRandomSample();
    Node* cloned = cloneRandomOptimal(orig);
    printRandomLL(orig);
    printRandomLL(cloned);
    cout << "Distinct heads? " << (orig != cloned) << "\n";
    return 0;
}
