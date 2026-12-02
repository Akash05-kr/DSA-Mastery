#include <bits/stdc++.h>
using namespace std;

struct FlatNode {
    int data;
    FlatNode* next;
    FlatNode* child;
    FlatNode(int d) : data(d), next(nullptr), child(nullptr) {}
};

void printFlat(FlatNode* head) {
    for (FlatNode* t = head; t; t = t->child) {
        cout << t->data << (t->child ? " -> " : "");
    }
    cout << "\n";
}

FlatNode* buildSampleFlat() {
    FlatNode* h = new FlatNode(5);
    h->child = new FlatNode(7); h->child->child = new FlatNode(8); h->child->child->child = new FlatNode(30);
    h->next = new FlatNode(10); h->next->child = new FlatNode(20);
    h->next->next = new FlatNode(19); h->next->next->child = new FlatNode(22); h->next->next->child->child = new FlatNode(50);
    h->next->next->next = new FlatNode(28); h->next->next->next->child = new FlatNode(35);
    return h;
}

FlatNode* mergeChildLists(FlatNode* a, FlatNode* b) {
    FlatNode dummy(0);
    FlatNode* res = &dummy;
    while (a && b) {
        if (a->data <= b->data) {
            res->child = a;
            a = a->child;
        } else {
            res->child = b;
            b = b->child;
        }
        res = res->child;
        res->next = nullptr;
    }
    res->child = a ? a : b;
    if (dummy.child) dummy.child->next = nullptr;
    return dummy.child;
}

FlatNode* flattenLinkedList(FlatNode* head) {
    if (!head || !head->next) return head;
    FlatNode* mergedTail = flattenLinkedList(head->next);
    return mergeChildLists(head, mergedTail);
}

int main() {
    printFlat(flattenLinkedList(buildSampleFlat()));
    return 0;
}
