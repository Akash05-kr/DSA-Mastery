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

Node* cloneRandomHashMap(Node* head) {
    if (!head) return nullptr;
    unordered_map<Node*, Node*> mp;
    for (Node* cur = head; cur; cur = cur->next) mp[cur] = new Node(cur->data);
    for (Node* cur = head; cur; cur = cur->next) {
        mp[cur]->next = cur->next ? mp[cur->next] : nullptr;
        mp[cur]->random = cur->random ? mp[cur->random] : nullptr;
    }
    return mp[head];
}

int main() {
    Node* orig = buildRandomSample();
    Node* cloned = cloneRandomHashMap(orig);
    printRandomLL(orig);
    printRandomLL(cloned);
    cout << "Distinct heads? " << (orig != cloned) << "\n";
    return 0;
}
