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

int lengthOfLoop(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) {
            int len = 1;
            fast = fast->next;
            while (fast != slow) {
                fast = fast->next;
                len++;
            }
            return len;
        }
    }
    return 0;
}

int main() {
    Node* head = buildLL({1, 2, 3, 4, 5});
    Node* tail = head;
    while (tail->next) tail = tail->next;
    tail->next = head->next->next; // 5 -> 3 creates cycle
    cout << lengthOfLoop(head) << "\n";
    cout << lengthOfLoop(buildLL({1, 2, 3})) << "\n";
    return 0;
}
