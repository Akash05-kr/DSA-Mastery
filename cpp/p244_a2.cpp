#include <bits/stdc++.h>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x, ListNode* n = nullptr) : val(x), next(n) {}
};

ListNode* mkList(const vector<int>& a) {
    ListNode d(0);
    ListNode* t = &d;
    for (int x : a) { t->next = new ListNode(x); t = t->next; }
    return d.next;
}

struct NodeGreater {
    bool operator()(const ListNode* a, const ListNode* b) const {
        return a->val > b->val;
    }
};

ListNode* mergeKLists(const vector<ListNode*>& lists) {
    priority_queue<ListNode*, vector<ListNode*>, NodeGreater> pq;
    for (ListNode* head : lists) {
        if (head) pq.push(head);
    }
    ListNode dummy(0);
    ListNode* tail = &dummy;
    while (!pq.empty()) {
        ListNode* node = pq.top();
        pq.pop();
        tail->next = node;
        tail = tail->next;
        if (node->next) pq.push(node->next);
    }
    return dummy.next;
}

int main() {
    vector<ListNode*> lists = {mkList({1, 4, 5}), mkList({1, 3, 4}), mkList({2, 6})};
    for (ListNode* c = mergeKLists(lists); c; c = c->next) cout << c->val << (c->next ? " " : "\n");
    return 0;
}
