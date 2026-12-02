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

ListNode* mergeKBrute(const vector<ListNode*>& lists) {
    vector<int> vals;
    for (ListNode* cur : lists) {
        while (cur) { vals.push_back(cur->val); cur = cur->next; }
    }
    sort(vals.begin(), vals.end());
    ListNode dummy(0);
    ListNode* tail = &dummy;
    for (int v : vals) { tail->next = new ListNode(v); tail = tail->next; }
    return dummy.next;
}

int main() {
    vector<ListNode*> lists = {mkList({1, 4, 5}), mkList({1, 3, 4}), mkList({2, 6})};
    for (ListNode* c = mergeKBrute(lists); c; c = c->next) cout << c->val << (c->next ? " " : "\n");
    return 0;
}
