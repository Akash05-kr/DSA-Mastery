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

int lengthOfLoopMap(Node* head) {
    unordered_map<Node*, int> stepMap;
    int timer = 1;
    for (Node* cur = head; cur; cur = cur->next, timer++) {
        if (stepMap.count(cur)) return timer - stepMap[cur];
        stepMap[cur] = timer;
    }
    return 0;
}

int main() {
    Node* head = buildLL({1, 2, 3, 4, 5});
    Node* tail = head;
    while (tail->next) tail = tail->next;
    tail->next = head->next->next; // 5 -> 3 creates cycle
    cout << lengthOfLoopMap(head) << "\n";
    return 0;
}
