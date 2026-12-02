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

FlatNode* flattenBrute(FlatNode* head) {
    vector<int> vals;
    for (FlatNode* col = head; col; col = col->next) {
        for (FlatNode* row = col; row; row = row->child) vals.push_back(row->data);
    }
    sort(vals.begin(), vals.end());
    FlatNode dummy(0);
    FlatNode* tail = &dummy;
    for (int x : vals) {
        tail->child = new FlatNode(x);
        tail = tail->child;
    }
    return dummy.child;
}

int main() {
    printFlat(flattenBrute(buildSampleFlat()));
    return 0;
}
